import json, os, sys
app_dir = sys.argv[1]
cfg = {
    "configId": "global",
    "appName": "Global External",
    "developerName": "Global External Dev",
    "accentColor": "#00BFFF",
    "backgroundMode": "pink_love_gif",
    "backgroundUrl": "",
    "contactType": "whatsapp",
    "discordUrl": "",
    "whatsappUrl": "https://api.whatsapp.com/send?phone=%2B50232509982",
    "logoUrl": "",
    "features": ["144 FPS","Aimbody Cache","Aimcabeza / AimHead","Aimcuello","Aimdrag","AIMLOCK","Aimpecho","Holo Armas Verde","Holo Armas Rosa","Reset Guest","Modo Original Seguro","Fondo Animado GIF","Efectos de Audio FX","Anti-Tamper SHA256"]
}
with open(os.path.join(app_dir, "SHBuildConfig.json"), "w") as f:
    json.dump(cfg, f)
print("SHBuildConfig.json created OK")
