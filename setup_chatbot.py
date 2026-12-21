"""
One-time setup for the AI Coding Chatbot.
Run ONCE before starting the app:
    python setup_chatbot.py
"""
import subprocess, sys, os

MODEL_DIR  = os.path.join(os.path.dirname(__file__), "chatbot_data", "models")
MODEL_FILE = "ai_tutor.gguf"
# DeepSeek Coder 1.3B Instruct Q4 - ~0.8 GB, strictly trained on code, brilliant accuracy & 2x faster than Phi-2
HF_REPO    = "TheBloke/deepseek-coder-1.3b-instruct-GGUF"
HF_FILENAME = "deepseek-coder-1.3b-instruct.Q4_K_M.gguf"   # filename in the HF repo

def install(pkg):
    subprocess.check_call([sys.executable, "-m", "pip", "install", pkg, "-q"])

def main():
    print("=" * 60)
    print("  AI Coding Chatbot — One-Time Setup")
    print("=" * 60)

    # 1. Packages
    print("\n[1/3] Installing / verifying packages...")
    for pkg in ["ctransformers", "faiss-cpu", "sentence-transformers", "huggingface_hub", "flask"]:
        try:
            install(pkg)
            print(f"  OK  {pkg}")
        except Exception as e:
            print(f"  WARN  {pkg}: {e}")

    # 2. Directories
    print("\n[2/3] Creating directories...")
    os.makedirs(MODEL_DIR, exist_ok=True)
    os.makedirs(os.path.join(os.path.dirname(__file__), "chatbot_data", "rag_index"), exist_ok=True)
    print("  OK")

    # 3. Model download
    model_path = os.path.join(MODEL_DIR, MODEL_FILE)
    if os.path.exists(model_path):
        size_gb = os.path.getsize(model_path) / (1024 ** 3)
        print(f"\n[3/3] Model already downloaded ({size_gb:.2f} GB) — skipping.")
    else:
        print(f"\n[3/3] Downloading DeepSeek Coder 1.3B Q4 (~0.8 GB, one-time)...")
        print(f"      Repo : {HF_REPO}")
        try:
            from huggingface_hub import hf_hub_download
            downloaded = hf_hub_download(
                repo_id=HF_REPO,
                filename=HF_FILENAME,
                local_dir=MODEL_DIR,
                local_dir_use_symlinks=False,
            )
            # Rename to ai_tutor.gguf
            import shutil
            shutil.move(downloaded, model_path)
            print("  OK  DeepSeek Coder downloaded and saved as ai_tutor.gguf")
        except Exception as e:
            print(f"  ERROR: {e}")
            print(f"\n  Manual download URL:")
            print(f"  https://huggingface.co/{HF_REPO}/resolve/main/{HF_FILENAME}")
            print(f"  Save as: {model_path}")
            return

    print("\n" + "=" * 60)
    print("  Setup complete!  DeepSeek AI model ready.")
    print("  Now run:  python app.py")
    print("  Then open:  http://localhost:5000/chatbot")
    print("=" * 60)

if __name__ == "__main__":
    main()
