'use strict';
function isSafeExternalUrl(value){if(typeof value!=='string'||!value.trim())return false;try{const url=new URL(value);return(url.protocol==='https:'||url.protocol==='http:')&&Boolean(url.hostname)}catch{return false}}
export{isSafeExternalUrl};