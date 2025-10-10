#!/usr/bin/env python3
"""
Quick test script to verify the new follow-up features work correctly.
Run this after starting the FastAPI server.
"""

import requests
import json

BASE_URL = "http://localhost:8080"

def test_endpoints():
    print("🧪 Testing new follow-up features...\n")
    
    # Test 1: Check if server is running
    print("1. Testing server connection...")
    try:
        response = requests.get(f"{BASE_URL}/")
        if response.status_code == 200:
            print("   ✅ Server is running")
        else:
            print(f"   ❌ Server returned status {response.status_code}")
            return
    except requests.exceptions.ConnectionError:
        print("   ❌ Server is not running. Please start it with:")
        print("      uvicorn ai_viewer:app --host 0.0.0.0 --port 8080 --reload")
        return
    
    # Test 2: Check /ai endpoint returns conversations field
    print("\n2. Testing /ai endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/ai")
        data = response.json()
        if 'conversations' in data:
            print("   ✅ /ai endpoint includes conversations field")
            print(f"   📊 Conversations: {len(data.get('conversations', []))} entries")
        if 'image_hash' in data:
            print("   ✅ /ai endpoint includes image_hash field")
            test_hash = data.get('image_hash', '')
            if test_hash:
                print(f"   🔑 Image hash: {test_hash[:16]}...")
        else:
            print("   ⚠️  No image_hash in response (might not have screenshots yet)")
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    # Test 3: Check /history endpoint
    print("\n3. Testing /history endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/history")
        history = response.json()
        print(f"   ✅ History loaded: {len(history)} entries")
        
        # Check if any entries have conversations
        entries_with_convs = sum(1 for entry in history if entry.get('conversations'))
        print(f"   💬 Entries with conversations: {entries_with_convs}")
        
        # Get a sample hash for testing follow-up
        if history:
            sample_entry = history[-1]  # Get last entry
            sample_hash = sample_entry.get('image_hash')
            if sample_hash:
                print(f"   🔑 Sample hash for testing: {sample_hash[:16]}...")
                return sample_hash
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    return None

def test_followup(image_hash):
    """Test the follow-up endpoint (optional - requires API credits)"""
    print("\n4. Testing /ask_followup endpoint structure...")
    print("   ⚠️  Skipping actual API call to save credits")
    print("   💡 To test manually, use the UI after starting the server")
    print(f"   📝 Test payload would be:")
    print(f"      POST {BASE_URL}/ask_followup")
    print(f"      {{\"question\": \"Test question?\", \"image_hash\": \"{image_hash[:16]}...\"}}")

def main():
    print("=" * 60)
    print("🚀 Silent Screenshot AI - New Features Test")
    print("=" * 60)
    
    sample_hash = test_endpoints()
    
    if sample_hash:
        test_followup(sample_hash)
    
    print("\n" + "=" * 60)
    print("✨ Test completed!")
    print("=" * 60)
    print("\n📚 Next steps:")
    print("   1. Open http://localhost:8080 in your browser")
    print("   2. Take a screenshot or view latest response")
    print("   3. Try the Quick Action buttons")
    print("   4. Ask a follow-up question")
    print("   5. Check conversation history appears")
    print("\n🎯 Good luck with your interview!")

if __name__ == "__main__":
    main()

