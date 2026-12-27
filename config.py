# Fixed choices stored in a tuple
SUPPORTED_MODELS = ("demo-model", "flash")

# Assistant settings stored in a dictionary
CONFIG = {
    "app_name": "Campus Knowledge Assistant",
    "model_name": SUPPORTED_MODELS[0],
    "temperature": 0.7,
    "max_tokens": 300,
    "user_name": "Aayushi Jain",
    "memory_enabled": True,
}

def show_config():
    print("\n--- Active Configuration ---")
    for key, value in CONFIG.items():
        print(f"{key}: {value}")
