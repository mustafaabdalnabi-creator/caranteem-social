import {bundle} from '@remotion/bundler';import {renderMedia,selectComposition} from '@remotion/renderer';import path from 'path';
import {createRequire} from 'module';const browserExecutable=process.env.CHROME||createRequire(import.meta.url)('playwright').chromium.executablePath();
const serveUrl=await bundle({entryPoint:path.resolve('src/index.jsx')});
const composition=await selectComposition({serveUrl,id:'Hello',browserExecutable});
await renderMedia({composition,serveUrl,codec:'h264',outputLocation:process.argv[2]||'out.mp4',browserExecutable,chromeMode:'chrome-for-testing'});console.log('ok');
