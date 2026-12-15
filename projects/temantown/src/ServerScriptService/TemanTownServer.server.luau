--[[
	TemanTownServer — titik masuk. Menjalankan semua NPC yang ada di
	Workspace.TemanNPCs (dan NPC yang ditambahkan belakangan).

	Struktur yang diharapkan:

		Workspace
		├── TemanNPCs          (Folder)
		│   └── Teman         (Model R15: Humanoid + HumanoidRootPart)
		└── TemanWaypoints     (Folder)  -- opsional
		    ├── 1             (Part, Anchored, CanCollide off)
		    ├── 2
		    └── 3
]]

local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Config = require(ReplicatedStorage:WaitForChild("TemanTown"):WaitForChild("Config"))
local NpcController = require(script.Parent:WaitForChild("TemanTown"):WaitForChild("NpcController"))
local Patrol = require(script.Parent:WaitForChild("TemanTown"):WaitForChild("Patrol"))

local controllers = {}

local patrol = Patrol.fromWorkspace(Config.WaypointFolderName)
if patrol:isEmpty() then
	warn(
		string.format(
			"[TemanTown] Folder '%s' kosong atau tidak ada. NPC hanya akan idle & melambai di tempat.",
			Config.WaypointFolderName
		)
	)
else
	print(string.format("[TemanTown] %d waypoint ditemukan.", patrol:count()))
end

local function startNpc(model)
	if controllers[model] then
		return
	end

	local controller, reason = NpcController.new(model, Config, patrol)
	if not controller then
		warn(string.format("[TemanTown] %s dilewati: %s.", model:GetFullName(), tostring(reason)))
		return
	end

	controllers[model] = controller
	controller:start()
	print(string.format("[TemanTown] %s berjalan.", model.Name))
end

local function watchModel(model)
	if model:IsA("Model") then
		-- Beri waktu sebentar supaya part & Humanoid selesai dimuat.
		task.defer(startNpc, model)
	end
end

-- Coba folder dulu; kalau belum ada, tunggu sampai dibuat.
local npcFolder = workspace:FindFirstChild(Config.NPCFolderName) or workspace:WaitForChild(Config.NPCFolderName, 30)

if npcFolder then
	for _, child in ipairs(npcFolder:GetChildren()) do
		watchModel(child)
	end

	npcFolder.ChildAdded:Connect(watchModel)
else
	warn(
		string.format(
			"[TemanTown] Folder '%s' tidak ditemukan di Workspace. Buat folder itu lalu masukkan Model NPC (R15) ke dalamnya.",
			Config.NPCFolderName
		)
	)
end
