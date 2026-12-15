// Gera a alternativa sem JavaScript com o desenho em repouso de site/flor.js.
// Executar com node tools/flower-svg.mjs na atualização da obra.
import { readFileSync, writeFileSync } from "node:fs";
import { runInNewContext } from "node:vm";

const renderer = readFileSync(new URL("../site/flor.js", import.meta.url), "utf8");
const out = [];
// Coordenadas relativas inteiras reduzem o peso das 442 nervuras.
const scale = 20;
const round = (value) => Math.round(value * scale);

class Path2D {
  commands = "";
  moveTo(x, y) {
    this.x = round(x);
    this.y = round(y);
    this.commands += "M" + this.x + " " + this.y + "l";
  }
  lineTo(x, y) {
    const dx = round(x) - this.x;
    const dy = round(y) - this.y;
    this.commands += " " + dx + " " + dy;
    this.x += dx;
    this.y += dy;
  }
  closePath() {
    this.commands += "Z";
  }
}

let gradientId = 0;
const ctx = {
  globalAlpha: 1,
  save() {},
  restore() {
    out.push("</g>");
  },
  translate(x, y) {
    out.push(`<g transform="translate(${x} ${y}) scale(${1 / scale})">`);
  },
  rotate(angle) {
    if (angle) throw Error("Gerar em posição neutra.");
  },
  createLinearGradient(x1, y1, x2, y2) {
    const id = "g" + gradientId++;
    const stops = [];
    return {
      addColorStop(offset, color) {
        stops.push(`<stop offset="${offset.toFixed(4)}" stop-color="${color}"/>`);
      },
      svg() {
        out.push(
          `<linearGradient id="${id}" gradientUnits="userSpaceOnUse" x1="${round(x1)}" y1="${round(y1)}" x2="${round(x2)}" y2="${round(y2)}">${stops.join("")}</linearGradient>`,
        );
        return "url(#" + id + ")";
      },
    };
  },
  paint(path, attributes) {
    if (path.id) {
      out.push(`<use href="#${path.id}" ${attributes}/>`);
    } else {
      out.push(`<path ${attributes} d="${path.commands}"/>`);
    }
  },
  fill(path) {
    if (!path.id) {
      path.id = "p" + gradientId;
      out.push(`<defs><path id="${path.id}" d="${path.commands}"/></defs>`);
    }
    this.paint(path, `fill="${this.fillStyle.svg()}" opacity="${this.globalAlpha}"`);
  },
  stroke(path) {
    this.paint(
      path,
      `fill="none" stroke="${this.strokeStyle}" stroke-width="${(this.lineWidth * scale).toFixed(4)}"`,
    );
  },
};
runInNewContext(
  renderer +
    `
  out.push('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+flowerSize+' '+flowerSize+'">');
  drawFlower(ctx,1);
  out.push('</svg>');
`,
  { Path2D, ctx, out },
);
writeFileSync(new URL("../site/flor.svg", import.meta.url), out.join("\n") + "\n");
