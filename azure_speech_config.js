// Azure Speech SDK Configuration
const speechConfig = {
    subscriptionKey: 'ByHzGUbscNZu6s8abKMuskvpwrdfSBBQ195dzrqFaGoAUTyCuOp0JQQJ99BJACrIdLPXJ3w3AAAYACOG6LZK',
    region: 'southafricanorth',
    endpoint: 'https://southafricanorth.api.cognitive.microsoft.com/',
    language: 'en-US'
};

// Export for use in other files
if (typeof module !== 'undefined' && module.exports) {
    module.exports = speechConfig;
} else {
    window.azureSpeechConfig = speechConfig;
}
