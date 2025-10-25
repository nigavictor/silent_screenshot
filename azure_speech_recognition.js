// Azure Speech Recognition Module
class AzureSpeechRecognition {
    constructor(config) {
        this.config = config;
        this.recognizer = null;
        this.isListening = false;
        this.onResult = null;
        this.onStart = null;
        this.onEnd = null;
        this.onError = null;
    }

    // Initialize Azure Speech SDK
    async initialize() {
        try {
            // Wait for SDK to be available globally
            let attempts = 0;
            const maxAttempts = 100; // 10 seconds max wait
            
            while (attempts < maxAttempts) {
                // Check for the correct Azure Speech SDK global variable
                if (typeof window.SpeechSDK !== 'undefined' && window.SpeechSDK.SpeechConfig) {
                    this.sdk = window.SpeechSDK;
                    console.log('✅ Found Azure Speech SDK as window.SpeechSDK');
                    break;
                } else if (typeof sdk !== 'undefined' && sdk.SpeechConfig) {
                    this.sdk = sdk;
                    console.log('✅ Found SDK as global sdk');
                    break;
                } else if (typeof window.sdk !== 'undefined' && window.sdk.SpeechConfig) {
                    this.sdk = window.sdk;
                    console.log('✅ Found SDK as window.sdk');
                    break;
                } else if (typeof window.speechSdk !== 'undefined' && window.speechSdk.SpeechConfig) {
                    this.sdk = window.speechSdk;
                    console.log('✅ Found SDK as window.speechSdk');
                    break;
                }
                
                console.log(`Attempt ${attempts + 1}: SDK not found yet...`);
                await new Promise(resolve => setTimeout(resolve, 100));
                attempts++;
            }
            
            if (!this.sdk || !this.sdk.SpeechConfig) {
                throw new Error('Azure Speech SDK not loaded after 10 seconds');
            }
            
            // Create speech config
            this.speechConfig = this.sdk.SpeechConfig.fromSubscription(
                this.config.subscriptionKey,
                this.config.region
            );
            
            // Set language
            this.speechConfig.speechRecognitionLanguage = this.config.language;
            
            // Create audio config (use default microphone)
            this.audioConfig = this.sdk.AudioConfig.fromDefaultMicrophoneInput();
            
            console.log('✅ Azure Speech SDK initialized successfully');
            return true;
        } catch (error) {
            console.error('❌ Failed to initialize Azure Speech SDK:', error);
            return false;
        }
    }

    // Start recognition
    async start() {
        if (!this.sdk) {
            console.error('❌ Azure Speech SDK not initialized');
            return false;
        }

        try {
            // Create recognizer
            this.recognizer = new this.sdk.SpeechRecognizer(this.speechConfig, this.audioConfig);
            
            // Set up event handlers
            this.recognizer.recognizing = (s, e) => {
                console.log('🎤 Recognizing:', e.result.text);
            };

            this.recognizer.recognized = (s, e) => {
                if (e.result.reason === this.sdk.ResultReason.RecognizedSpeech) {
                    console.log('🎉 Final result:', e.result.text);
                    if (this.onResult) {
                        this.onResult(e.result.text);
                    }
                }
            };

            this.recognizer.sessionStarted = (s, e) => {
                console.log('✅ Azure Speech session started');
                this.isListening = true;
                if (this.onStart) {
                    this.onStart();
                }
            };

            this.recognizer.sessionStopped = (s, e) => {
                console.log('⏹️ Azure Speech session stopped');
                this.isListening = false;
                if (this.onEnd) {
                    this.onEnd();
                }
            };

            this.recognizer.canceled = (s, e) => {
                console.log('❌ Azure Speech canceled:', e.reason);
                this.isListening = false;
                if (this.onError) {
                    this.onError(e.reason);
                }
            };

            // Start recognition
            this.recognizer.startContinuousRecognitionAsync(
                () => {
                    console.log('✅ Azure Speech recognition started');
                },
                (error) => {
                    console.error('❌ Failed to start Azure Speech recognition:', error);
                    if (this.onError) {
                        this.onError(error);
                    }
                }
            );

            return true;
        } catch (error) {
            console.error('❌ Error starting Azure Speech recognition:', error);
            if (this.onError) {
                this.onError(error);
            }
            return false;
        }
    }

    // Stop recognition
    async stop() {
        if (this.recognizer && this.isListening) {
            try {
                await this.recognizer.stopContinuousRecognitionAsync();
                console.log('✅ Azure Speech recognition stopped');
                this.isListening = false;
            } catch (error) {
                console.error('❌ Error stopping Azure Speech recognition:', error);
            }
        }
    }

    // Set event handlers
    setOnResult(callback) {
        this.onResult = callback;
    }

    setOnStart(callback) {
        this.onStart = callback;
    }

    setOnEnd(callback) {
        this.onEnd = callback;
    }

    setOnError(callback) {
        this.onError = callback;
    }

    // Check if listening
    getIsListening() {
        return this.isListening;
    }

    // Dispose resources
    dispose() {
        if (this.recognizer) {
            this.recognizer.close();
            this.recognizer = null;
        }
        this.isListening = false;
    }
}

// Export for use
if (typeof module !== 'undefined' && module.exports) {
    module.exports = AzureSpeechRecognition;
} else {
    window.AzureSpeechRecognition = AzureSpeechRecognition;
}
