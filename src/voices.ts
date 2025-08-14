import fs from 'fs';
import textToSpeech from '@google-cloud/text-to-speech';

const client = new textToSpeech.v1beta1.TextToSpeechClient();

const [result] = await client.listVoices({
    languageCode: 'en-US',
});
const voices = result.voices;

// save to json file
fs.writeFileSync('voices.json', JSON.stringify(voices, null, 2));
console.log('✅ Voices saved to voices.json');

console.log('Voices:');
voices?.forEach(voice => {
    console.log(`Name: ${voice.name}`);
    console.log(`  SSML Voice Gender: ${voice.ssmlGender}`);
    console.log(`  Natural Sample Rate Hertz: ${voice.naturalSampleRateHertz}`);
    console.log('  Supported languages:');
    voice.languageCodes?.forEach(languageCode => {
        console.log(`    ${languageCode}`);
    });
});
