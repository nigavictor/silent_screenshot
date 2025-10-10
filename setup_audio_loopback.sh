#!/bin/bash

# Setup Audio Loopback for capturing system audio
# Works with both PulseAudio and PipeWire

echo "=========================================="
echo "🔊 Audio Loopback Setup"
echo "=========================================="
echo ""

# Check if PipeWire-PulseAudio or PulseAudio is running
if pgrep -x pipewire-pulse > /dev/null; then
    echo "✅ PipeWire-PulseAudio detected"
    AUDIO_SYSTEM="pipewire"
elif pgrep -x pulseaudio > /dev/null; then
    echo "✅ PulseAudio detected"
    AUDIO_SYSTEM="pulseaudio"
else
    echo "❌ No PulseAudio or PipeWire detected"
    echo "Cannot set up audio loopback"
    exit 1
fi

echo ""
echo "🔧 Creating audio loopback module..."
echo "This will route your speaker output to a virtual microphone"
echo ""

# Load the loopback module
pactl load-module module-loopback latency_msec=1

if [ $? -eq 0 ]; then
    echo ""
    echo "=========================================="
    echo "✅ Audio Loopback Created Successfully!"
    echo "=========================================="
    echo ""
    echo "🎯 Next Steps:"
    echo ""
    echo "1. Select the Virtual Microphone in Chrome:"
    echo "   a. Go to: http://localhost:8080"
    echo "   b. Click 🎤 button"
    echo "   c. Browser will ask for microphone permission"
    echo "   d. Look for dropdown to select microphone"
    echo "   e. Choose: 'Monitor of [Your Output Device]'"
    echo "      OR 'Loopback from...'"
    echo "      OR anything with 'Monitor' in the name"
    echo ""
    echo "2. Alternative: Chrome Settings:"
    echo "   a. Go to: chrome://settings/content/microphone"
    echo "   b. Find 'localhost:8080'"
    echo "   c. Select the 'Monitor of...' device"
    echo ""
    echo "3. Test it:"
    echo "   a. Play a YouTube video or any audio"
    echo "   b. Click 🎤 in your app"
    echo "   c. Should capture the audio from video!"
    echo ""
    echo "=========================================="
    echo "🎤 How to Use in Interview:"
    echo "=========================================="
    echo ""
    echo "1. Join Zoom/Teams interview"
    echo "2. When interviewer asks question:"
    echo "   - Click 🎤 button"
    echo "   - Interviewer's voice (from computer audio) will be captured"
    echo "   - AI will transcribe and answer"
    echo "3. Read answer and respond naturally"
    echo ""
    echo "=========================================="
    echo "🔊 To REMOVE Loopback Later:"
    echo "=========================================="
    echo ""
    echo "Run this command:"
    echo "  pactl unload-module module-loopback"
    echo ""
    echo "Or reboot computer (loopback doesn't persist)"
    echo ""
    echo "⚠️ NOTE: You may hear slight echo/feedback"
    echo "Use headphones to monitor your own audio!"
    echo ""
else
    echo "❌ Failed to create audio loopback"
    echo ""
    echo "Try manual setup:"
    echo "1. pactl list short modules"
    echo "2. pactl load-module module-loopback"
    echo ""
    exit 1
fi
