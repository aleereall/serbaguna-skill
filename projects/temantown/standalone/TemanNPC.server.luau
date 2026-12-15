--[[
	TemanNPC.server.luau — versi SATU FILE (tanpa Rojo)
	=====================================================

	Untuk yang cuma mau cepat jalan di Studio:

	1. Studio -> ServerScriptService -> klik kanan -> Insert Object -> Script
	2. Hapus isi default, tempel seluruh file ini.
	3. Isi ANIMATIONS di bawah dengan asset ID animasimu (lihat docs/02-resep-animasi-teman.md).
	4. Buat Folder "TemanNPCs" di Workspace, masukkan Model R15 ke dalamnya.
	5. (Opsional) Folder "TemanWaypoints" berisi Part transparan.
	6. Play.

	Catatan: file ini juga bisa ditaruh DI DALAM model NPC (bukan di
	ServerScriptService). Kalau ditaruh di dalam model, script hanya
	mengurus NPC itu saja.

	Versi modular + konfigurasi terpisah ada di src/ (pakai Rojo).
]]

local Players = game:GetService("Players")
local PathfindingService = game:GetService("PathfindingService")
local Workspace = game:GetService("Workspace")

-- ====== ISI ASSET ID DI SINI ======
local ANIMATIONS = {
	-- Boleh lebih dari satu: idle varian dipilih acak, biar NPC tidak kompak.
	Idle = {},
	Walk = "",
	Wave = "",
}

-- Dipakai kalau ANIMATIONS di atas kosong. Ini animasi katalog Roblox,
-- cuma untuk mengetes NPC sebelum animasi Blender-mu jadi.
local FALLBACK_ANIMATIONS = {
	Idle = { "rbxassetid://656117400" },
	Walk = "rbxassetid://656121766",
	Wave = "rbxassetid://656117878",
}

-- ====== PENGATURAN ======
local NPC_FOLDER_NAME = "TemanNPCs"
local WAYPOINT_FOLDER_NAME = "TemanWaypoints"
local WALK_SPEED = 8 -- stud/detik
local IDLE_SECONDS = 5 -- lama diam sebelum lanjut ke waypoint berikutnya
local GREET_DISTANCE = 12 -- stud
local GREET_COOLDOWN = 20 -- detik
local WAVE_SECONDS = 2.4 -- durasi animasi Wave
local AGENT_PARAMS = {
	AgentRadius = 2,
	AgentHeight = 5,
	AgentCanJump = true,
	AgentMaxSlope = 45,
}

-- ====== WAYPOINT ======
local function collectWaypoints()
	local parts = {}
	local folder = Workspace:FindFirstChild(WAYPOINT_FOLDER_NAME)
	if not folder then
		return parts
	end

	for _, child in ipairs(folder:GetChildren()) do
		if child:IsA("BasePart") then
			table.insert(parts, child)
		end
	end

	table.sort(parts, function(a, b)
		local numberA = tonumber(a.Name)
		local numberB = tonumber(b.Name)
		if numberA and numberB then
			return numberA < numberB
		end
		return a.Name < b.Name
	end)

	return parts
end

local waypoints = collectWaypoints()
if #waypoints == 0 then
	warn(string.format("[TemanTown] Folder '%s' kosong/tidak ada. NPC hanya akan idle & melambai.", WAYPOINT_FOLDER_NAME))
end

local waypointIndex = 1

local function nextWaypointPosition()
	local alive = {}
	for _, part in ipairs(waypoints) do
		if part.Parent then
			table.insert(alive, part)
		end
	end

	if #alive == 0 then
		return nil
	end

	local position = alive[waypointIndex].Position
	waypointIndex = (waypointIndex % #alive) + 1
	return position
end

-- ====== ANIMASI ======
local function cleanIds(list)
	local ids = {}
	if type(list) ~= "table" then
		return ids
	end
	for _, assetId in ipairs(list) do
		if type(assetId) == "string" and assetId ~= "" then
			table.insert(ids, assetId)
		end
	end
	return ids
end

local function loadTrack(animator, assetId)
	local animation = Instance.new("Animation")
	animation.AnimationId = assetId

	local ok, track = pcall(function()
		return animator:LoadAnimation(animation)
	end)

	if not ok then
		warn(string.format("[TemanTown] Gagal memuat animasi %s (%s)", assetId, tostring(track)))
		return nil
	end

	return track
end

-- Satu asset ID tunggal, atau nil kalau belum diisi.
local function pickId(primary, fallback)
	if type(primary) == "string" and primary ~= "" then
		return primary
	end
	if type(fallback) == "string" and fallback ~= "" then
		return fallback
	end
	return nil
end

-- ====== SATU NPC ======
local function runNpc(model)
	local humanoid = model:FindFirstChildOfClass("Humanoid")
	if not humanoid then
		warn(string.format("[TemanTown] %s dilewati: tidak punya Humanoid.", model:GetFullName()))
		return
	end

	local root = model:FindFirstChild("HumanoidRootPart")
	if not root then
		warn(string.format("[TemanTown] %s dilewati: tidak punya HumanoidRootPart.", model:GetFullName()))
		return
	end

	humanoid.WalkSpeed = WALK_SPEED

	local animator = humanoid:FindFirstChildOfClass("Animator")
	if not animator then
		animator = Instance.new("Animator")
		animator.Parent = humanoid
	end

	local idleTracks = {}
	local idleIds = cleanIds(ANIMATIONS.Idle)
	if #idleIds == 0 then
		idleIds = cleanIds(FALLBACK_ANIMATIONS.Idle)
	end
	for _, assetId in ipairs(idleIds) do
		local track = loadTrack(animator, assetId)
		if track then
			track.Priority = Enum.AnimationPriority.Idle
			table.insert(idleTracks, track)
		end
	end

	local walkId = pickId(ANIMATIONS.Walk, FALLBACK_ANIMATIONS.Walk)
	local waveId = pickId(ANIMATIONS.Wave, FALLBACK_ANIMATIONS.Wave)

	local walkTrack = walkId and loadTrack(animator, walkId) or nil
	if walkTrack then
		walkTrack.Priority = Enum.AnimationPriority.Movement
	end

	local waveTrack = waveId and loadTrack(animator, waveId) or nil
	if waveTrack then
		waveTrack.Priority = Enum.AnimationPriority.Action
	end

	local currentIdle = nil
	local lastGreet = -math.huge

	local function playIdle()
		if #idleTracks == 0 then
			return
		end
		if currentIdle and currentIdle.IsPlaying then
			return
		end
		currentIdle = idleTracks[math.random(#idleTracks)]
		currentIdle:Play(0.25)
	end

	local function stopIdle()
		if currentIdle then
			currentIdle:Stop(0.25)
			currentIdle = nil
		end
	end

	local function nearestPlayerRoot()
		local best, bestDistance = nil, GREET_DISTANCE
		for _, player in ipairs(Players:GetPlayers()) do
			local character = player.Character
			local playerRoot = character and character:FindFirstChild("HumanoidRootPart")
			if playerRoot then
				local distance = (playerRoot.Position - root.Position).Magnitude
				if distance <= bestDistance then
					best, bestDistance = playerRoot, distance
				end
			end
		end
		return best
	end

	local function canGreet()
		return (os.clock() - lastGreet) >= GREET_COOLDOWN
	end

	local function greet(playerRoot)
		if not waveTrack then
			return
		end

		lastGreet = os.clock()
		stopIdle()
		if walkTrack and walkTrack.IsPlaying then
			walkTrack:Stop(0.25)
		end

		local flatTarget = Vector3.new(playerRoot.Position.X, root.Position.Y, playerRoot.Position.Z)
		if (flatTarget - root.Position).Magnitude > 0.1 then
			root.CFrame = CFrame.lookAt(root.Position, flatTarget)
		end

		waveTrack:Play(0.15)
		task.wait(WAVE_SECONDS)
		waveTrack:Stop(0.2)
	end

	local function walkTo(targetPosition)
		local path = PathfindingService:CreatePath(AGENT_PARAMS)
		local ok = pcall(function()
			path:ComputeAsync(root.Position, targetPosition)
		end)

		if walkTrack and not walkTrack.IsPlaying then
			walkTrack:Play(0.2)
		end

		if ok and path.Status == Enum.PathStatus.Success then
			for _, waypoint in ipairs(path:GetWaypoints()) do
				if waypoint.Action == Enum.PathWaypointAction.Jump then
					humanoid.Jump = true
				end

				humanoid:MoveTo(waypoint.Position)
				if not humanoid.MoveToFinished:Wait(6) then
					break
				end

				local playerRoot = nearestPlayerRoot()
				if playerRoot and canGreet() then
					humanoid:MoveTo(root.Position)
					greet(playerRoot)
					break
				end
			end
		else
			humanoid:MoveTo(targetPosition)
			humanoid.MoveToFinished:Wait(8)
		end

		if walkTrack and walkTrack.IsPlaying then
			walkTrack:Stop(0.25)
		end
	end

	task.spawn(function()
		while model.Parent do
			playIdle()

			local idleUntil = os.clock() + IDLE_SECONDS
			while os.clock() < idleUntil do
				task.wait(0.2)

				local playerRoot = nearestPlayerRoot()
				if playerRoot and canGreet() then
					greet(playerRoot)
					playIdle()
					idleUntil = os.clock() + IDLE_SECONDS
				end
			end

			local target = nextWaypointPosition()
			if target then
				stopIdle()
				walkTo(target)
			end
		end
	end)
end

-- ====== MODE: DI DALAM MODEL, ATAU DI SERVERScriptSERVICE ======
local parent = script.Parent

if parent and parent:IsA("Model") and parent:FindFirstChildOfClass("Humanoid") then
	-- Script ditempel di dalam NPC: urus NPC itu saja.
	runNpc(parent)
else
	local folder = Workspace:FindFirstChild(NPC_FOLDER_NAME)
	if not folder then
		folder = Workspace:WaitForChild(NPC_FOLDER_NAME, 30)
	end

	if folder then
		for _, child in ipairs(folder:GetChildren()) do
			if child:IsA("Model") then
				task.defer(runNpc, child)
			end
		end

		folder.ChildAdded:Connect(function(child)
			if child:IsA("Model") then
				task.defer(runNpc, child)
			end
		end)
	else
		warn(string.format("[TemanTown] Folder '%s' tidak ditemukan di Workspace.", NPC_FOLDER_NAME))
	end
end
