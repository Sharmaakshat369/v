import os

def run():
    print("🚀 Starting VC Due Diligence AI...")

    os.system("uvicorn app.main:app --reload")


if __name__ == "__main__":
    run()