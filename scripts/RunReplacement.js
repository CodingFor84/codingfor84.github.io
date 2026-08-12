// F5 to run this file

import { updateFiles, updateFilesDry } from '../MY LIBS/updateFiles/updateFiles.js';
import { regexReplaceAllExceptInsideDelimiters } from '../MY LIBS/baseline/regexExceptWhen.js';

let $dryRun = false;
$dryRun = true;

// Perform a regex replace on all markdown files, but only when match does NOT appear inside code block
updateFiles('content/tios-system/*.md', (content, filePath) => {
    // console.log(filePath);
    
    return regexReplaceAllExceptInsideDelimiters(
        content, 
        [   // Delimiters
            ['```','```'], 
            ['`', '`'],
            ['\\[','\\]'], 
            ['(?<=\\])\\(', '\\)']
            // add more delimiters as needed
        ], 
        // '\\s(NZ)\\b',
        // REGEX SEARCH:
        '\\bL.',
        // REPLACE:
        '`L`.'
        // '[$&]($&)'   // linkify
    );

}, true, $dryRun);