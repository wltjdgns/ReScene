"""Reads one view of a ReScene scene and projects its reflector rectangles.

    python load_view.py <scene dir> [view index] [train|test]   -> writes <scene>_<split>_<index>.jpg (image | normal | depth | reflector mask + rectangles | plane id)

Requires numpy and opencv-python."""
import os, sys, json, math
os.environ["OPENCV_IO_ENABLE_OPENEXR"] = "1"  # must be set before cv2 is imported
import cv2, numpy as np


def exr(path):  # OpenCV returns BGR: flip to RGB / xyz
    return cv2.imread(path, cv2.IMREAD_UNCHANGED)[..., 2::-1].astype(np.float32)


def load_view(scene, i, split="test"):
    """Dict of numpy arrays for view i: image (H, W, 3; linear for train, sRGB in [0, 1] for test), alpha (H, W),
    normal (H, W, 3; world space, 0 in the background), depth (H, W; camera z-depth, NaN in the background),
    refl (H, W bool; test only), plane (H, W uint8 group id of planes.json; test of complex scenes only), c2w (4, 4), K (3, 3)."""
    meta = json.load(open(f"{scene}/transforms_{split}.json")); s = f"{scene}/{split}/{i:03d}"
    if split == "train":
        image = exr(f"{s}_rgb.exr"); alpha = cv2.imread(f"{s}_mask.png", 0) / 255.0
    else:
        x = cv2.imread(f"{s}_rgba.png", cv2.IMREAD_UNCHANGED); image = x[..., 2::-1] / 255.0; alpha = x[..., 3] / 255.0
    depth = exr(f"{s}_depth.exr")[..., 0]; depth[depth > 1e9] = np.nan  # background is stored as 1e10
    H, W = depth.shape; f = W / 2 / math.tan(meta["camera_angle_x"] / 2)
    v = {"image": image, "alpha": alpha, "normal": exr(f"{s}_normal.exr"), "depth": depth,
         "c2w": np.array(meta["frames"][i]["transform_matrix"]), "K": np.array([[f, 0, W / 2], [0, f, H / 2], [0, 0, 1]])}
    if split == "test":
        v["refl"] = cv2.imread(f"{s}_refl.png", 0) > 127
        if os.path.exists(f"{s}_plane.png"): v["plane"] = cv2.imread(f"{s}_plane.png", 0)
    return v


def project_rects(rects, c2w, K):
    """Pixel corners (N, 4, 2) of the rectangles (centre, half-edge u, half-edge v) of gt_planes.npy that face the camera and lie in front of it.
    Cameras follow the NeRF / Blender convention: x right, y up, looking along -z."""
    out = []
    for c, u, v in rects:
        if (c2w[:3, 3] - c) @ np.cross(u, v) <= 0: continue  # seen from behind
        p = (np.array([c - u - v, c + u - v, c + u + v, c - u + v]) - c2w[:3, 3]) @ c2w[:3, :3]
        if (p[:, 2] >= 0).any(): continue
        out.append(np.stack([K[0, 2] + K[0, 0] * p[:, 0] / -p[:, 2], K[1, 2] - K[1, 1] * p[:, 1] / -p[:, 2]], -1))
    return np.array(out).reshape(-1, 4, 2)


if __name__ == "__main__":
    scene = sys.argv[1].rstrip("/"); i = int(sys.argv[2]) if len(sys.argv) > 2 else 0; split = sys.argv[3] if len(sys.argv) > 3 else "test"
    v = load_view(scene, i, split); fg = ~np.isnan(v["depth"]); white = lambda x: np.where(fg[..., None], x, 1.0)
    d = v["depth"]; lo, hi = np.nanpercentile(d, [1, 99]); z = np.nan_to_num(1 - (d - lo) / (hi - lo)).clip(0, 1)
    tiles = [white(np.clip(v["image"], 0, 1) ** (1 / 2.2 if split == "train" else 1)), white(v["normal"] * 0.5 + 0.5),
             white(cv2.applyColorMap((z * 255).astype(np.uint8), cv2.COLORMAP_TURBO)[..., ::-1] / 255.0)]
    if split == "test":
        m = white(np.where(v["refl"][..., None], [0.0, 0.51, 0.78], 0.85)); m = np.ascontiguousarray((m * 255).astype(np.uint8))
        if os.path.exists(f"{scene}/gt_planes.npy"):
            cv2.polylines(m, np.round(project_rects(np.load(f"{scene}/gt_planes.npy"), v["c2w"], v["K"])).astype(np.int32), True, (230, 25, 75), 2)
        tiles.append(m / 255.0)
        if "plane" in v:
            g = v["plane"]; pal = np.random.default_rng(0).uniform(0.2, 1.0, (256, 3)); pal[0] = 0.85
            tiles.append(white(pal[g]))
    out = f"{os.path.basename(scene)}_{split}_{i:03d}.jpg"
    cv2.imwrite(out, (np.concatenate(tiles, 1)[..., ::-1] * 255).astype(np.uint8)); print(out)
