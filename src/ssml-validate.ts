import ssmlCheck from "ssml-check";
import fs from 'fs';

const ssmlFile = process.argv[2];


if (!ssmlFile) {
    console.error('Please provide an SSML file path as an argument.');
    process.exit(1);
}

const ssml = fs.readFileSync(ssmlFile, 'utf8');

console.log(ssml.length);


await ssmlCheck.check(ssml, { platform: "google" });

