#!/usr/bin/env python3

import sys
import os
import time
import requests
from dotenv import load_dotenv
from config import SCENARIOS, DEFAULT_TARGET_NUMBER, DEFAULT_MODEL, DEFAULT_VOICE

load_dotenv()

API_KEY = os.getenv("BLAND_API_KEY")
TARGET_NUMBER = os.getenv("TARGET_NUMBER", DEFAULT_TARGET_NUMBER)
OUTBOUND_NUMBER = os.getenv("BLAND_OUTBOUND_NUMBER")

# Ensure directories exist
os.makedirs("transcripts", exist_ok=True)
os.makedirs("recordings", exist_ok=True)

def trigger_call(scenario):
    payload = {
        "phone_number": TARGET_NUMBER,
        "task": scenario["system_prompt"],
        "voice": scenario.get("voice", DEFAULT_VOICE),
        "model": DEFAULT_MODEL,
        "record": True,
        "reduce_latency": True,
        "wait_for_greeting": True,
        "max_duration": 6
    }
    if OUTBOUND_NUMBER:
        payload["from"] = OUTBOUND_NUMBER

    headers = {"authorization": API_KEY, "Content-Type": "application/json"}
    r = requests.post("https://api.bland.ai/v1/calls", json=payload, headers=headers)
    r.raise_for_status()
    return r.json().get("call_id")

def save_call_artifacts(call_id, scenario_id):
    headers = {"authorization": API_KEY}
    try:
        # Wait briefly for transcript/audio generation
        time.sleep(5)
        r = requests.get(f"https://api.bland.ai/v1/calls/{call_id}", headers=headers)
        if r.status_code != 200:
            print(f"[-] Failed to fetch call details for saving: {r.status_code}")
            return
        data = r.json()
        
        # Format & Save Transcript
        transcript = ""
        summary = data.get("summary", "")
        if summary:
            transcript += f"=== AI Summary ===\n{summary}\n==================\n\n"
        
        transcripts_list = data.get("transcripts", [])
        if transcripts_list:
            for entry in transcripts_list:
                transcript += f"{entry.get('user', 'Speaker').capitalize()}: {entry.get('text', '')}\n"
        else:
            transcript += data.get("concatenated_transcript") or "[No transcript]"

        with open(f"transcripts/transcript-{scenario_id}-{call_id}.txt", "w", encoding="utf-8") as f:
            f.write(transcript)
        print(f"[+] Transcript saved: transcripts/transcript-{scenario_id}-{call_id}.txt")

        # Download Recording (with polling/retries)
        rec_headers = {"authorization": API_KEY, "content-type": "audio/mpeg"}
        max_attempts = 12
        attempt = 1
        success = False
        while attempt <= max_attempts:
            print(f"[*] Fetching recording (attempt {attempt}/{max_attempts})...")
            rec_res = requests.get(f"https://api.bland.ai/v1/recordings/{call_id}", headers=rec_headers)
            if rec_res.status_code == 200:
                with open(f"recordings/recording-{scenario_id}-{call_id}.mp3", "wb") as f:
                    f.write(rec_res.content)
                print(f"[+] Recording saved: recordings/recording-{scenario_id}-{call_id}.mp3")
                success = True
                break
            else:
                print(f"[-] Recording not ready yet (status: {rec_res.status_code}). Retrying in 10 seconds...")
                time.sleep(10)
                attempt += 1
        
        if not success:
            print("[-] Recording not available or failed to download after all attempts.")
    except Exception as e:
        print(f"[!] Error saving call artifacts: {e}")

def poll_call_completion(call_id, scenario_id):
    headers = {"authorization": API_KEY}
    print(f"[*] Polling call {call_id} for completion...")
    
    start_time = time.time()
    while time.time() - start_time < 360: # 6 min max
        try:
            r = requests.get(f"https://api.bland.ai/v1/calls/{call_id}", headers=headers)
            r.raise_for_status()
            data = r.json()
            
            completed = data.get("completed", False)
            status = data.get("status")
            queue_status = data.get("queue_status", "unknown")
            
            if queue_status == "queued":
                print(f"    [Queue] Call is queued in Bland.ai, waiting to dial... (Elapsed: {int(time.time() - start_time)}s)")
            elif status == "in-progress" or queue_status == "started":
                print(f"    [Active] Call is in-progress / speaking... (Elapsed: {int(time.time() - start_time)}s)")
            else:
                print(f"    Status: {status} (Queue: {queue_status}, Completed: {completed})")

            if completed or status in ["completed", "ended", "failed"]:
                save_call_artifacts(call_id, scenario_id)
                return True
        except Exception as e:
            print(f"[!] Polling error: {e}")

        time.sleep(5)
        
    print("[-] Timeout reached. Fetching whatever artifacts are available...")
    save_call_artifacts(call_id, scenario_id)
    return False

def main():
    # Check for specific scenario filter
    selected_scenario = sys.argv[1] if len(sys.argv) > 1 else None

    # Resolve active scenarios
    to_run = SCENARIOS
    if selected_scenario:
        to_run = [s for s in SCENARIOS if s["id"] == selected_scenario or s["id"].endswith(selected_scenario)]
        if not to_run:
            print(f"[!] Scenario '{selected_scenario}' not found.")
            sys.exit(1)

    if not API_KEY or API_KEY == "your_bland_api_key_here":
        print("[!] Error: BLAND_API_KEY is not configured in .env file.")
        sys.exit(1)

    print(f"[*] Calling test line: {TARGET_NUMBER}")
    for idx, s in enumerate(to_run, 1):
        print(f"\n[{idx}/{len(to_run)}] Starting: {s['name']} ({s['id']})")
        try:
            call_id = trigger_call(s)
            print(f"[+] Call placed successfully. ID: {call_id}")
            poll_call_completion(call_id, s["id"])
        except Exception as e:
            print(f"[!] Error placing call: {e}")

        if idx < len(to_run):
            print("[*] Waiting 3 seconds before the next call...")
            time.sleep(3)

if __name__ == "__main__":
    main()
