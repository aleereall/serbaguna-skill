--[[
	Config — semua angka dan nama yang mungkin mau kamu ubah, di satu tempat.

	Dimuat oleh server (TemanTownServer) dan bisa juga dipakai client
	kalau nanti mau bikin UI debug.
]]

local Config = {}

-- Nama folder di Workspace. NPC dibaca dari sini.
Config.NPCFolderName = "TemanNPCs"

-- Nama folder waypoint di Workspace. Boleh tidak ada: NPC jadi idle di tempat.
Config.WaypointFolderName = "TemanWaypoints"

-- Pengaturan gerak
Config.WalkSpeed = 8 -- stud/detik, jalan santai warga town
Config.IdleSeconds = 5 -- berapa lama diam sebelum lanjut ke waypoint berikutnya
Config.GreetDistance = 12 -- stud: jarak pemain dianggap "dekat"
Config.GreetCooldown = 20 -- detik: jeda minimum antar lambaian
Config.WaveSeconds = 2.4 -- durasi animasi Wave (60 frame @30fps = 2 detik, lebihkan sedikit)

--[[
	Asset ID hasil "Publish to Roblox" di Animation Editor.
	Kosongkan kalau animasi Blender-mu belum jadi — NPC akan pakai
	FallbackAnimations di bawah supaya tetap hidup dan bisa dites.

	Idle boleh lebih dari satu: dipilih acak supaya NPC tidak kompak.
	  Idle  -> Looping ON,  Priority Idle
	  Walk  -> Looping ON,  Priority Movement
	  Wave  -> Looping OFF, Priority Action
]]
Config.Animations = {
	Idle = {},
	Walk = "",
	Wave = "",
}

--[[
	Animasi katalog Roblox. Bukan buatanmu — cuma untuk mengetes pipeline
	sebelum animasimu selesai. Hapus isinya kalau Config.Animations sudah terisi.
]]
Config.FallbackAnimations = {
	Idle = { "rbxassetid://656117400" }, -- Ninja idle
	Walk = "rbxassetid://656121766", -- Ninja walk
	Wave = "rbxassetid://656117878", -- Ninja jump, sementara untuk lambai
}

-- Parameter PathfindingService
Config.AgentParams = {
	AgentRadius = 2,
	AgentHeight = 5,
	AgentCanJump = true,
	AgentMaxSlope = 45,
}

return Config
