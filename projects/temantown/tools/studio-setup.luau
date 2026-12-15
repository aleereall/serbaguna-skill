--[[
	TemanTown — Setup otomatis untuk Studio (jalankan di Command Bar)
	--------------------------------------------------------------------
	Buka Roblox Studio, View -> Command Bar, tempel seluruh isi file ini,
	lalu Enter.

	Yang dibuat:
	  * Folder "TemanNPCs" di Workspace
	  * Folder "TemanWaypoints" di Workspace
	  * 6 Part waypoint melingkar (transparan, anchored, tidak solid)

	Yang TIDAK bisa dibuat script ini: model rig R15. Itu harus lewat
	tombol: tab Avatar (atau Home) -> Character -> pilih R15 -> klik style.
	Setelah rig muncul, rename jadi "Teman" dan pindahkan ke folder TemanNPCs.
]]

local Workspace = game:GetService("Workspace")

local WAYPOINT_COUNT = 6
local RADIUS = 14 -- jarak waypoint dari titik pusat
local HEIGHT = 3 -- tinggi part: sedikit di atas lantai

local function ensureFolder(name)
	local existing = Workspace:FindFirstChild(name)
	if existing and existing:IsA("Folder") then
		return existing, false
	end

	local folder = Instance.new("Folder")
	folder.Name = name
	folder.Parent = Workspace
	return folder, true
end

local npcFolder, npcCreated = ensureFolder("TemanNPCs")
local waypointFolder, waypointCreated = ensureFolder("TemanWaypoints")

if not waypointCreated then
	-- Bersihkan waypoint lama supaya tidak dobel.
	for _, child in ipairs(waypointFolder:GetChildren()) do
		if child:IsA("BasePart") then
			child:Destroy()
		end
	end
end

for index = 1, WAYPOINT_COUNT do
	local angle = (index - 1) / WAYPOINT_COUNT * math.pi * 2

	local part = Instance.new("Part")
	part.Name = tostring(index)
	part.Size = Vector3.new(2, 2, 2)
	part.Position = Vector3.new(math.cos(angle) * RADIUS, HEIGHT, math.sin(angle) * RADIUS)
	part.Anchored = true
	part.CanCollide = false
	part.CanQuery = false
	part.CanTouch = false
	part.Transparency = 1
	part.Parent = waypointFolder
end

print("[TemanTown] Selesai:")
print(string.format("  - TemanNPCs     %s", npcCreated and "(dibuat)" or "(sudah ada)"))
print(string.format("  - TemanWaypoints %s, %d waypoint", waypointCreated and "(dibuat)" or "(diisi ulang)", WAYPOINT_COUNT))
print("[TemanTown] Langkah berikutnya: tab Avatar -> Character -> R15, rename jadi 'Teman',")
print("[TemanTown] pindahkan ke folder TemanNPCs, lalu Play.")
