import fs from "fs";
import textToSpeech from "@google-cloud/text-to-speech";
import { google } from "@google-cloud/text-to-speech/build/protos/protos";

const client = new textToSpeech.v1beta1.TextToSpeechClient();

function secondsToTimecode(seconds: number, fps = 25) {
  const totalFrames = Math.round(seconds * fps);
  const hours = Math.floor(totalFrames / (3600 * fps));
  const minutes = Math.floor((totalFrames % (3600 * fps)) / (60 * fps));
  const secs = Math.floor((totalFrames % (60 * fps)) / fps);
  const frames = totalFrames % fps;
  return `${String(hours).padStart(2, "0")}:${String(minutes).padStart(
    2,
    "0"
  )}:${String(secs).padStart(2, "0")}:${String(frames).padStart(2, "0")}`;
}

async function main() {
  // read from terminal param
  const ssmlFile = process.argv[2];

  if (!ssmlFile) {
    console.error("Please provide an SSML file path as an argument.");
    process.exit(1);
  }
  const companyName = process.argv[3];

  if (!companyName) {
    console.error("Please provide a company name as an argument.");
    process.exit(1);
  }

  const rawLines = fs.readFileSync(ssmlFile, "utf8");
  let ssml = rawLines
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&apos;");

  /**
   * en-US-Standard-I
   * en-IN-Standard-B
   * en-IN-Standard-F
   * en-US-Chirp3-HD-Kore
   * en-US-Polyglot-1 - MALE
   *
   * en-GB-Standard-N - FEMALE
   *
   */
  const voiceName = "en-US-Polyglot-1";
  const ssmlGender = "MALE";
  const languageCode = "en-US";

  const request = {
    input: { ssml },
    // voice: { languageCode: 'en-US', name: 'en-US-News-K', ssmlGender: "FEMALE" },
    // voice: { languageCode: 'en-US', name: voiceName, ssmlGender: "MALE" },
    voice: {
      languageCode: languageCode,
      name: voiceName,
      ssmlGender: ssmlGender,
    },
    audioConfig: { audioEncoding: "MP3" },
    enableTimePointing: [
      google.cloud.texttospeech.v1beta1.SynthesizeSpeechRequest.TimepointType
        .SSML_MARK,
    ],
  } as google.cloud.texttospeech.v1beta1.ISynthesizeSpeechRequest;

  const [response] = await client.synthesizeSpeech(request);

  if (!response.audioContent) {
    throw new Error("Failed to synthesize speech");
  }

  // Save audio
  fs.writeFileSync(
    `${companyName}-${voiceName}.mp3`,
    response.audioContent,
    "binary"
  );
  console.log(`✅ Narration saved as ${companyName}-${voiceName}.mp3`);
  const FPS = 30;

  const markersFileName = `${companyName}-${voiceName}-timestamps.json`;

  // save original timestamp to json file
  fs.writeFileSync(
    markersFileName,
    JSON.stringify(response.timepoints, null, 2)
  );
  console.log(`✅ Markers saved as ${markersFileName}`);

  // Generate markers CSV
  // let csv = "Marker Name, Start Timecode, End Timecode, Color, Note\n";

  // response.timepoints?.forEach(tp => {
  //   if (tp.timeSeconds) {
  //     const tc = secondsToTimecode(tp.timeSeconds, FPS);
  //     csv += `${tp.markName},${tc},${tc},Green,\n`;
  //   }
  // });

  // const markersFileName = `${companyName}-${voiceName}-markers.csv`;
  // fs.writeFileSync(markersFileName, csv);
  // console.log(`✅ Markers saved as ${markersFileName}`);
}

main().catch(console.error);
