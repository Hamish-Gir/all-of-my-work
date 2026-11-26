import time
from AppKit import NSSpeechSynthesizer

def speak_text(text):
    # Initialize with default system voice
    synth = NSSpeechSynthesizer.alloc().initWithVoice_(None)
    
    print(f"Speaking: {text}")
    synth.startSpeakingString_(text)
    
    # Wait until it finishes speaking (otherwise the script ends early)
    while synth.isSpeaking():
        time.sleep(0.1)

if __name__ == "__main__":
    speak_text("Test")
