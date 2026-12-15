--[[
	Patrol — mengumpulkan waypoint dari sebuah folder di Workspace
	dan memberi titik tujuan berikutnya secara bergiliran.

	Dipisah dari NpcController supaya gampang diganti: kalau nanti mau NPC
	yang mengikuti pemain, cukup bikin modul lain dengan method yang sama
	(nextPosition / isEmpty).
]]

local Patrol = {}
Patrol.__index = Patrol

local function collectParts(container)
	local parts = {}
	if not container then
		return parts
	end
	for _, child in ipairs(container:GetChildren()) do
		if child:IsA("BasePart") then
			table.insert(parts, child)
		end
	end
	-- Urut berdasarkan nama kalau namanya angka, biar jalurnya bisa diatur.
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

function Patrol.fromWorkspace(folderName)
	local folder = workspace:FindFirstChild(folderName)
	local self = setmetatable({}, Patrol)
	self.parts = collectParts(folder)
	self.index = 1
	return self
end

function Patrol:isEmpty()
	return #self.parts == 0
end

function Patrol:count()
	return #self.parts
end

-- Mengembalikan Vector3 tujuan berikutnya, atau nil kalau tidak ada waypoint.
function Patrol:nextPosition()
	local alive = {}
	for _, part in ipairs(self.parts) do
		if part.Parent then
			table.insert(alive, part)
		end
	end

	if #alive == 0 then
		return nil
	end

	-- Jaga-jaga kalau ada part yang dihapus, index bisa melewati batas.
	if self.index > #alive then
		self.index = 1
	end

	local position = alive[self.index].Position
	self.index = (self.index % #alive) + 1
	return position
end

return Patrol
