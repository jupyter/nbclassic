const fs = require('fs');
const path = require('path');
const less = require('less');

const name = process.argv[2];
const staticDir = path.resolve(__dirname, '..', 'nbclassic', 'static');
const styleDir = path.join(staticDir, 'style');
const input = path.join(styleDir, `${name}.less`);
const output = path.join(styleDir, `${name}.min.css`);
const outputName = path.basename(output);

const source = fs.readFileSync(input, 'utf8');

less.render(source, {
  filename: input,
  paths: [styleDir],
  sourceMap: {
    sourceMapInputFilename: input,
    sourceMapOutputFilename: outputName,
    sourceMapFilename: `${outputName}.map`,
    // less strips sourceMapBasepath as a literal prefix of the resolved filename.
    sourceMapBasepath: staticDir,
    sourceMapRootpath: '..',
  },
}).then((result) => {
  fs.writeFileSync(output, result.css, 'utf8');
  fs.writeFileSync(`${output}.map`, result.map, 'utf8');
}).catch((err) => {
  console.error('Failed to build', name, err);
  process.exit(1);
});
