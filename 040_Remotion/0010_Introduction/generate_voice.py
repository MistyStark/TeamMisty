import requests
import json
import os

VOICEVOX_URL = "http://localhost:50021"
TEXT = "臨時ニュースです。"
SPEAKER_ID = 2  # 四国めたん ノーマル
OUTPUT_PATH = r"D:\100_MyFolderD\000_TeamMisty\040_Remotion\0010_Introduction\public\news_voice.wav"

def generate_voice():
    # 1. 音声合成用クエリを作成
    print(f"Generating audio query for: '{TEXT}' (speaker: {SPEAKER_ID})")
    query_res = requests.post(
        f"{VOICEVOX_URL}/audio_query",
        params={"text": TEXT, "speaker": SPEAKER_ID},
        timeout=30
    )
    query_res.raise_for_status()
    query_data = query_res.json()

    # ニュースキャスターっぽくするため速度をやや遅く、イントネーションを強調
    query_data["speedScale"] = 0.85
    query_data["intonationScale"] = 1.3

    # 2. 音声合成を実行
    print("Synthesizing audio...")
    synth_res = requests.post(
        f"{VOICEVOX_URL}/synthesis",
        params={"speaker": SPEAKER_ID},
        data=json.dumps(query_data),
        headers={"Content-Type": "application/json"},
        timeout=60
    )
    synth_res.raise_for_status()

    # 3. WAVファイルとして保存
    with open(OUTPUT_PATH, "wb") as f:
        f.write(synth_res.content)
    
    file_size = os.path.getsize(OUTPUT_PATH)
    print(f"Audio saved to: {OUTPUT_PATH} ({file_size} bytes)")

if __name__ == "__main__":
    generate_voice()
