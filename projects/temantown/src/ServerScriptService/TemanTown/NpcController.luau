--[[
	NpcController — satu NPC: idle, jalan ke waypoint, melambai ke pemain.

	Alur:
	  idle (sambil mengawasi pemain) -> jalan ke waypoint -> idle lagi -> ...

	Semua animation track dibuat dari Config, dengan FallbackAnimations kalau
	asset ID animasi buatan sendiri belum diisi.
]]

local Players = game:GetService("Players")
local PathfindingService = game:GetService("PathfindingService")

local NpcController = {}
NpcController.__index = NpcController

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

-- Mengubah daftar asset ID jadi daftar bersih (buang yang kosong / bukan string).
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

function NpcController.new(model, config, patrol)
	local humanoid = model:FindFirstChildOfClass("Humanoid")
	if not humanoid then
		return nil, "tidak punya Humanoid"
	end

	local root = model:FindFirstChild("HumanoidRootPart")
	if not root then
		return nil, "tidak punya HumanoidRootPart"
	end

	local self = setmetatable({}, NpcController)
	self.model = model
	self.humanoid = humanoid
	self.root = root
	self.config = config
	self.patrol = patrol

	self.running = false
	self.lastGreet = -math.huge
	self.currentIdle = nil
	self.walkTrack = nil
	self.waveTrack = nil
	self.idleTracks = {}

	humanoid.WalkSpeed = config.WalkSpeed

	return self
end

function NpcController:_loadAnimations()
	local animator = self.humanoid:FindFirstChildOfClass("Animator")
	if not animator then
		animator = Instance.new("Animator")
		animator.Parent = self.humanoid
	end

	local chosen = self.config.Animations
	local fallback = self.config.FallbackAnimations

	local idleIds = cleanIds(chosen.Idle)
	if #idleIds == 0 then
		idleIds = cleanIds(fallback.Idle)
		warn("[TemanTown] Animasi idle belum diisi, memakai animasi katalog sementara.")
	end

	local walkId = pickId(chosen.Walk, fallback.Walk)
	local waveId = pickId(chosen.Wave, fallback.Wave)

	for _, assetId in ipairs(idleIds) do
		local track = loadTrack(animator, assetId)
		if track then
			track.Priority = Enum.AnimationPriority.Idle
			table.insert(self.idleTracks, track)
		end
	end

	if walkId then
		self.walkTrack = loadTrack(animator, walkId)
		if self.walkTrack then
			self.walkTrack.Priority = Enum.AnimationPriority.Movement
		end
	end

	if waveId then
		self.waveTrack = loadTrack(animator, waveId)
		if self.waveTrack then
			self.waveTrack.Priority = Enum.AnimationPriority.Action
		end
	end
end

-- ====== ANIMASI ======

function NpcController:playIdle()
	if #self.idleTracks == 0 then
		return
	end
	if self.currentIdle and self.currentIdle.IsPlaying then
		return
	end

	local track = self.idleTracks[math.random(#self.idleTracks)]
	self.currentIdle = track
	track:Play(0.25)
end

function NpcController:stopIdle()
	if self.currentIdle then
		self.currentIdle:Stop(0.25)
		self.currentIdle = nil
	end
end

function NpcController:playWalk()
	if not self.walkTrack or self.walkTrack.IsPlaying then
		return
	end
	self.walkTrack:Play(0.2)
end

function NpcController:stopWalk()
	if self.walkTrack and self.walkTrack.IsPlaying then
		self.walkTrack:Stop(0.25)
	end
end

-- ====== PEMAIN ======

local function characterRoot(player)
	local character = player.Character
	if not character then
		return nil
	end
	return character:FindFirstChild("HumanoidRootPart")
end

function NpcController:nearestPlayerRoot(maxDistance)
	local best, bestDistance = nil, maxDistance or math.huge

	for _, player in ipairs(Players:GetPlayers()) do
		local playerRoot = characterRoot(player)
		if playerRoot then
			local distance = (playerRoot.Position - self.root.Position).Magnitude
			if distance <= bestDistance then
				best, bestDistance = playerRoot, distance
			end
		end
	end

	return best, bestDistance
end

function NpcController:canGreet()
	return (os.clock() - self.lastGreet) >= self.config.GreetCooldown
end

-- Menghadap pemain, melambai sekali, lalu kembali diam.
function NpcController:greet(playerRoot)
	if not self.waveTrack then
		return
	end

	self.lastGreet = os.clock()
	self:stopIdle()
	self:stopWalk()

	local flatTarget = Vector3.new(playerRoot.Position.X, self.root.Position.Y, playerRoot.Position.Z)
	if (flatTarget - self.root.Position).Magnitude > 0.1 then
		self.root.CFrame = CFrame.lookAt(self.root.Position, flatTarget)
	end

	self.waveTrack:Play(0.15)
	task.wait(self.config.WaveSeconds)
	self.waveTrack:Stop(0.2)
end

-- ====== GERAK ======

function NpcController:walkTo(targetPosition)
	local path = PathfindingService:CreatePath(self.config.AgentParams)
	local ok = pcall(function()
		path:ComputeAsync(self.root.Position, targetPosition)
	end)

	self:playWalk()

	if ok and path.Status == Enum.PathStatus.Success then
		for _, waypoint in ipairs(path:GetWaypoints()) do
			if waypoint.Action == Enum.PathWaypointAction.Jump then
				self.humanoid.Jump = true
			end

			self.humanoid:MoveTo(waypoint.Position)
			if not self.humanoid.MoveToFinished:Wait(6) then
				break
			end

			-- Sempatkan menyapa pemain di tengah perjalanan.
			local playerRoot = self:nearestPlayerRoot(self.config.GreetDistance)
			if playerRoot and self:canGreet() then
				self.humanoid:MoveTo(self.root.Position)
				self:greet(playerRoot)
				break
			end
		end
	else
		-- Jalur gagal dihitung: coba jalan lurus.
		self.humanoid:MoveTo(targetPosition)
		self.humanoid.MoveToFinished:Wait(8)
	end

	self:stopWalk()
end

-- ====== SIKLUS HIDUP ======

function NpcController:start()
	if self.running then
		return
	end

	self.running = true
	self:_loadAnimations()

	task.spawn(function()
		while self.running and self.model.Parent do
			self:playIdle()

			local idleUntil = os.clock() + self.config.IdleSeconds
			while os.clock() < idleUntil do
				task.wait(0.2)

				local playerRoot = self:nearestPlayerRoot(self.config.GreetDistance)
				if playerRoot and self:canGreet() then
					self:greet(playerRoot)
					self:playIdle()
					idleUntil = os.clock() + self.config.IdleSeconds
				end
			end

			local target = self.patrol and self.patrol:nextPosition() or nil
			if target then
				self:stopIdle()
				self:walkTo(target)
			end
		end
	end)
end

function NpcController:stop()
	self.running = false
	self:stopIdle()
	self:stopWalk()
end

return NpcController
