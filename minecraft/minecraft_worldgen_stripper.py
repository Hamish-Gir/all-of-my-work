import json
import zipfile
from pathlib import Path

JAR_PATH = Path("/Users/hgirowetz2029/Library/Application Support/minecraft/versions/26.3/26.3.jar")  # Point this to your version's .jar
OUT_DIR = Path(__file__).resolve().parent / "stripped_worldgen_datapack"

def write_json(rel_path: str, data: dict):
    target = OUT_DIR / rel_path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(data, indent=2), encoding="utf-8")

# 1. pack.mcmeta
write_json("pack.mcmeta", {
    "pack": {
        "description": "No features, carvers, structures, or noise caves",
        "pack_format": 48,
        "supported_formats": {"min_inclusive": 48, "max_inclusive": 99}
    }
})

with zipfile.ZipFile(JAR_PATH, "r") as jar:
    for entry in jar.namelist():
        # 2. Strip all Placed Features (trees, ores, grass, lakes, etc.)
        if entry.startswith("data/minecraft/worldgen/placed_feature/") and entry.endswith(".json"):
            write_json(entry, {
                "feature": "minecraft:oak",
                "placement": []
            })

        # 3. Strip all Structure Sets (villages, mineshafts, trial chambers, etc.)
        elif entry.startswith("data/minecraft/worldgen/structure_set/") and entry.endswith(".json"):
            write_json(entry, {
                "placement": {
                    "type": "minecraft:random_spread",
                    "salt": 0,
                    "separation": 1,
                    "spacing": 2
                },
                "structures": []
            })

        # 4. Strip Carvers + Feature lists from all Biomes
        elif entry.startswith("data/minecraft/worldgen/biome/") and entry.endswith(".json"):
            biome_data = json.loads(jar.read(entry).decode("utf-8"))
            biome_data["carvers"] = []
            biome_data["features"] = []
            write_json(entry, biome_data)

        # 5. Strip Noise Caves from Overworld noise_settings
        elif entry == "data/minecraft/worldgen/noise_settings/overworld.json":
            noise_data = json.loads(jar.read(entry).decode("utf-8"))
            final_density = noise_data["noise_router"]["final_density"]
            # Navigate the outer squeeze -> mul -> add -> min(terrain, caves) tree
            # Keep only terrain density before cave subtraction
            node = final_density
            while isinstance(node, dict):
                if node.get("type") == "minecraft:min" and "cave" in json.dumps(node.get("argument2", "")):
                    # Replace the min(terrain, caves) node in-place with argument1
                    arg1 = node["argument1"]
                    node.clear()
                    node.update(arg1)
                    break
                node = node.get("argument") or node.get("argument2") or node.get("argument1")
            write_json(entry, noise_data)

print(f"Done! Copy '{OUT_DIR}' into your world's datapacks folder.")