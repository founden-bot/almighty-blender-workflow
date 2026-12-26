import { gunzipSync } from "node:zlib";

const NGSP_MAGIC = 0x5053474e; // "NGSP" little-endian

/**
 * Inspect a 3D Gaussian Splat file (.spz, .ply, or .splat) without loading full GPU buffers.
 * Supports:
 *  - Niantic Scaniverse .spz (v1-v3 gzip stream and v4 NGSP header)
 *  - INRIA 3DGS .ply and SuperSplat / PlayCanvas compressed .ply
 *  - antimatter15 .splat (32 bytes per splat)
 */
export function inspectSplatBuffer(buffer, filename = "input") {
  const bytes = buffer instanceof Uint8Array ? buffer : new Uint8Array(buffer);
  const lower = filename.toLowerCase();

  // 1. Check .ply ASCII header ("ply\n" or "ply\r\n")
  if (bytes.length >= 4 && bytes[0] === 0x70 && bytes[1] === 0x6c && bytes[2] === 0x79 && (bytes[3] === 0x0a || bytes[3] === 0x0d)) {
    return inspectPly(bytes);
  }

  // 2. Check .spz (gzip-wrapped NGSP v1-v3 or raw NGSP v4 header)
  const isGzip = bytes.length >= 2 && bytes[0] === 0x1f && bytes[1] === 0x8b;
  const rawView = bytes.length >= 16 ? new DataView(bytes.buffer, bytes.byteOffset, bytes.byteLength) : null;
  if (rawView && rawView.getUint32(0, true) === NGSP_MAGIC) {
    return inspectSpzHeader(bytes, false);
  }
  if (isGzip) {
    const unzipped = gunzipSync(bytes);
    if (unzipped.length >= 16) {
      const dv = new DataView(unzipped.buffer, unzipped.byteOffset, unzipped.byteLength);
      if (dv.getUint32(0, true) === NGSP_MAGIC) {
        return inspectSpzHeader(unzipped, true, bytes.length);
      }
    }
  }

  // 3. Check antimatter15 .splat (32 bytes per splat)
  if (lower.endsWith(".splat") || (bytes.length > 0 && bytes.length % 32 === 0)) {
    const count = Math.floor(bytes.length / 32);
    const dv = new DataView(bytes.buffer, bytes.byteOffset, bytes.byteLength);
    let minX = Infinity, minY = Infinity, minZ = Infinity;
    let maxX = -Infinity, maxY = -Infinity, maxZ = -Infinity;
    const sample = Math.min(count, 200000);
    const step = Math.max(1, Math.floor(count / sample));
    for (let i = 0; i < count; i += step) {
      const off = i * 32;
      const x = dv.getFloat32(off, true);
      const y = dv.getFloat32(off + 4, true);
      const z = dv.getFloat32(off + 8, true);
      if (Number.isFinite(x) && Number.isFinite(y) && Number.isFinite(z)) {
        if (x < minX) minX = x; if (x > maxX) maxX = x;
        if (y < minY) minY = y; if (y > maxY) maxY = y;
        if (z < minZ) minZ = z; if (z > maxZ) maxZ = z;
      }
    }
    return {
      format: "splat",
      kind: "antimatter15 .splat (32 bytes/splat)",
      splatCount: count,
      fileBytes: bytes.length,
      axes: "camera (Y-down, Z-forward)",
      bounds: Number.isFinite(minX) ? { min: [minX, minY, minZ], max: [maxX, maxY, maxZ] } : null,
    };
  }

  throw new Error(`Unrecognized Gaussian splat file: ${filename}`);
}

function inspectSpzHeader(unpacked, gzipped, compressedBytes = unpacked.length) {
  const dv = new DataView(unpacked.buffer, unpacked.byteOffset, unpacked.byteLength);
  const version = dv.getUint32(4, true);
  const splatCount = dv.getUint32(8, true);
  const shDegree = unpacked[12];
  const fractionalBits = unpacked[13];
  const flags = unpacked[14];
  return {
    format: "spz",
    kind: `Niantic .spz v${version}`,
    version,
    splatCount,
    shDegree,
    fractionalBits,
    antialiased: Boolean(flags & 1),
    gzipped,
    fileBytes: compressedBytes,
    unpackedBytes: unpacked.length,
    axes: "glTF (Y-up, Z-back)",
  };
}

function inspectPly(bytes) {
  const maxHead = Math.min(bytes.length, 65536);
  const headStr = new TextDecoder("ascii").decode(bytes.subarray(0, maxHead));
  const endIdx = headStr.indexOf("end_header");
  if (endIdx < 0) throw new Error("Invalid PLY: missing end_header");
  const lines = headStr.slice(0, endIdx).split(/\r?\n/);

  let plyFormat = "unknown";
  const elements = [];
  let cur = null;
  for (const raw of lines) {
    const parts = raw.trim().split(/\s+/);
    if (parts[0] === "format") plyFormat = parts[1] || "unknown";
    else if (parts[0] === "element") {
      cur = { name: parts[1], count: Number(parts[2] || 0), props: [] };
      elements.push(cur);
    } else if (parts[0] === "property" && cur) {
      cur.props.push(parts[parts.length - 1]);
    }
  }

  const vertex = elements.find((e) => e.name === "vertex");
  const chunk = elements.find((e) => e.name === "chunk");
  const propSet = new Set(vertex?.props || []);
  const isSuperSplat = Boolean(chunk && propSet.has("packed_position"));
  const isInria3dgs = propSet.has("f_dc_0") && propSet.has("opacity") && propSet.has("scale_0");
  const shRestCount = (vertex?.props || []).filter((p) => p.startsWith("f_rest_")).length;
  const shDegree = shRestCount >= 45 ? 3 : shRestCount >= 24 ? 2 : shRestCount >= 9 ? 1 : 0;

  return {
    format: "ply",
    kind: isSuperSplat ? "SuperSplat / PlayCanvas compressed PLY" : isInria3dgs ? "INRIA 3DGS PLY" : "Standard PLY mesh/point cloud",
    plyEncoding: plyFormat,
    splatCount: vertex?.count ?? 0,
    chunkCount: chunk?.count ?? 0,
    shDegree,
    propertyCount: vertex?.props.length ?? 0,
    fileBytes: bytes.length,
    axes: isSuperSplat || isInria3dgs ? "camera (Y-down, Z-forward)" : "unknown",
  };
}
