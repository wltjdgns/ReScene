# ReScene: Relightable and Reflective Synthetic Dataset

49 synthetic scenes with planar reflectors (mirrors, glass, polished metal and stone, lacquer, still water) and planar non-reflective surfaces, for novel-view synthesis, inverse rendering and relighting. Every scene has ground truth under eight further environment maps, so a relit reflection can be checked against a reference, and per-view normal and depth ground truth.

Modelled and path-traced with Blender 4.2 LTS (Cycles), 800 x 800 pixels, 256 samples per pixel, transparent background.

* **basic** (16 scenes): one or two reflectors per scene, simple or furnished surroundings.
* **complex** (33 scenes): cluttered table tops with several reflectors of different materials, reflectors facing each other, and scenes whose planar surfaces do not reflect (fabric, cork, matte plastic, wood, cardboard). All planar surfaces are annotated with their material.

![One test view of each basic scene](preview.jpg)
![One test view of each complex scene](preview_complex.jpg)

## Ground truth per view

![Ground truth of one test view in five complex scenes](gt_overview.jpg)

One test view of five complex scenes, from left to right: the rendered image under the training illumination, albedo, roughness, world-space normal (shown as (n + 1) / 2), camera z-depth (grey scale, near dark, far light), the image-forming reflector mask (blue), the plane-group id (one colour per annotated planar surface; basic scenes have no plane id) and the same view relit under two further environment maps. `lockers` has planar surfaces but no reflector, so its reflector mask is empty.

## Download

Hugging Face Datasets: <https://huggingface.co/datasets/jikeho/ReScene>. One archive per scene (`ReScene_<scene>.tar`) and one archive with six environment maps.

    tar xf ReScene_<scene>.tar             # -> <scene>/
    tar xf ReScene_envmaps_21-26.tar       # -> envmaps/envmap21.exr ... envmap26.exr
    tar xf ReScene_points3d.tar            # -> <scene>/points3d.ply for all 49 scenes (optional, see below)

## Scenes

### basic

| Scene | Reflector(s) | Share of the reflector in the foreground | Reflector rectangles |
|---|---|---|---|
| mirror | framed standing mirror | 11.4 % | 1 |
| monitor | standing dark glass screen | 8.3 % | 1 |
| tablet | dark glass screen lying on the table | 10.9 % | 1 |
| flatmirror | mirror tile lying on the table | 13.8 % | 1 |
| window | glass pane in a frame | 13.9 % | 2 |
| glassbowl | hemispherical glass bowl (no planar reflector) | 14.8 % | none |
| metaldesk | polished metal desk top | 72.7 % | 1 |
| goldbox | gold cuboid (five visible faces) | 14.8 % | 5 |
| vanity | dressing mirror with smudges in a walnut frame | 8.8 % | 1 |
| kitchen | polished marble counter top | 64.7 % | 1 |
| frame | photograph behind glass | 10.2 % | 1 |
| office | monitor; tablet lying on the desk | 16.2 % | 2 |
| duo | 24-inch monitor; 11-inch tablet on a kickstand | 14.1 % | 2 |
| dresser | framed mirror; tablet on a stand | 17.0 % | 2 |
| gallery | photograph under glass; brass table mirror | 12.8 % | 2 |
| counter | marble top; stainless-steel splashback at a right angle | 55.1 % | 2 |

The first eight scenes have one reflector and simple props; the other eight are furnished with scanned props and textures.

### complex

| Scene | Image-forming planar surfaces | Other annotated planar surfaces | Share of the reflectors in the foreground | Rectangles in `gt_planes.npy` |
|---|---|---|---|---|
| acrylic | acrylic sheet (glossy acrylic) | – | 10.6 % | 1 |
| bath | floor (polished stone tile); wall (glazed tile); mirror; shower screen (glass) | – | 80.3 % | 4 |
| board | none | cork board, chalkboard | 0.0 % | 0 |
| brushed | none | splashback | 0.0 % | 0 |
| corner | mirror; mirror | – | 14.9 % | 2 |
| desk_mix | monitor (glass screen) | desk top, desk pad, storage bin | 10.2 % | 1 |
| entrance | glass partition (glass) | floor, door mat, locker body, locker door x 4, parcel x 2 | 16.6 % | 1 |
| fabric | none | pinboard | 0.0 % | 0 |
| facing | mirror; glass pane (glass) | – | 28.1 % | 2 |
| glasstable | table top (glass) | – | 28.7 % | 1 |
| glosstile | floor (polished stone tile) | – | 64.0 % | 1 |
| lacquer | table top (piano lacquer) | – | 36.4 % | 1 |
| ladder | metal sheet, roughness 0.02 (polished to satin steel); metal sheet, roughness 0.1 (polished to satin steel) | metal sheet, roughness 0.2, metal sheet, roughness 0.4 | 4.3 % | 2 |
| locker | none | locker body, locker door x 3 | 0.0 % | 0 |
| lockerroom | mirror | floor, locker body, locker door x 4, bench | 4.7 % | 1 |
| lockers | none | locker body x 2, locker door x 7, bench | 0.0 % | 0 |
| lounge | picture (photograph under glass); mirror | floor, rug | 10.7 % | 2 |
| metal_stone | counter (polished granite); copper sheet (polished copper); gold mirror | – | 47.0 % | 3 |
| panels | mirror | fabric, wood, plastic | 2.6 % | 1 |
| parcel | none | parcel | 0.0 % | 0 |
| parcel_mirror | mirror | parcel x 3 | 10.5 % | 1 |
| parcels | none | parcel x 5 | 0.0 % | 0 |
| plastic | none | storage bin x 2, cutting mat | 0.0 % | 0 |
| screens | monitor (glass screen); monitor (glass screen); tablet (glass screen); phone (glass screen) | – | 18.9 % | 4 |
| shelf | mirror back (mirror) | shelf side x 2, shelf board x 4, fabric bin | 17.6 % | 1 |
| showcase | plinth (piano lacquer); mirror back (mirror); front pane (glass); side pane (glass); side pane (glass); top pane (glass) | – | 47.6 % | 6 |
| tapestry | none | table runner, tapestry | 0.0 % | 0 |
| tilewall | none | floor, wall | 0.0 % | 0 |
| tinted | bronze mirror (tinted mirror) | table mat | 6.8 % | 1 |
| wafer | wafer (polished silicon); wafer (polished silicon); wafer (polished silicon) | bench mat | 14.9 % | 3 |
| water | water surface (still water) | – | 17.8 % | 1 |
| wooddesk | none | desk top, plywood box, pine board | 0.0 % | 0 |
| workshop | steel sheet (polished stainless steel) | bench top, steel plate, parcel | 8.4 % | 1 |

Share of the reflectors: pixels of `test/NNN_refl.png` inside the foreground, over every fifth test view. Scenes tagged `interreflection` in `planes.json` (corner, facing, showcase) have reflectors that see each other.

## Layout

The layout follows Synthetic4Relight.

    <scene>/
      transforms_train.json   transforms_test.json
      train/NNN_rgb.exr       100 views, linear RGB (float), training illumination
      train/NNN_rgb.png       the same view as sRGB with alpha
      train/NNN_mask.png      foreground mask (alpha)
      train/NNN_normal.exr    world-space normal (float32)
      train/NNN_depth.exr     camera z-depth (float32)
      test/NNN_rgba.png       50 views, sRGB with straight alpha, training illumination
      test/NNN_albedo.png     base colour
      test/NNN_rough.png      roughness
      test/NNN_refl.png       mask of the image-forming reflector(s)
      test/NNN_normal.exr     world-space normal (float32)
      test/NNN_depth.exr      camera z-depth (float32)
      test/NNN_plane.png      plane-group id (complex only)
      test_rli/envmap<E>_NNN.png   the 50 test views under environment map E = 6, 12, 21, 22, 23, 24, 25, 26 (sRGB, straight alpha)
      gt_planes.npy           rectangles of the image-forming reflectors (basic: not in glassbowl; complex: shape (0, 3, 3) in scenes without one)
      planes.json             all annotated planar surfaces with their materials (complex only)
      points3d.ply            initial point cloud (in ReScene_points3d.tar, see below)

* **Cameras**: `transforms_*.json` in the NeRF / Blender convention: `camera_angle_x` (horizontal field of view in radians) and, per frame, `file_path` and the 4 x 4 camera-to-world `transform_matrix` (camera looks along -z, y up).
* **`gt_planes.npy`**: float32 array of shape (K, 3, 3). Each rectangle is (centre, half-edge u, half-edge v) in world coordinates; u x v is the outward normal. Intended for evaluation and upper-bound experiments, not as a training input.
* **`test/NNN_refl.png`**: the pixels of the image-forming reflectors, for metrics inside and outside the reflector.
* **Normal and depth**: OpenEXR, float32, channels R, G, B. Normal: world-space shading normal (x, y, z in R, G, B), 0 in the background. Depth: distance along the camera axis (not along the ray), the same value in R, G and B, 1e10 in the background. Both refer to the first surface hit, so glass panes and water surfaces are included, and are rendered with one sample at the pixel centre (no anti-aliasing): edge pixels belong to one surface and are not blends.
* **`planes.json`** (complex): per planar surface `name`, `material`, `type` (conductor, dielectric, coated or transmissive dielectric), `metallic`, `f0`, `roughness` ([min, max] or "texture"), `coat`, `transmission`, `ior`, `base_color` ([r, g, b] or "texture"), `image_forming`, `group`, `face` and `rect` (centre, half-edge u, half-edge v as in `gt_planes.npy`). Only the designed planar surfaces are annotated; the Poly Haven props around them are not. `tags` lists scene properties (`interreflection`).
* **`test/NNN_plane.png`** (complex): 8-bit plane-group id, the `group` of `planes.json` (0 = none), without anti-aliasing. The id covers the whole object that carries an annotated surface, while `rect` covers only the annotated face(s): for a slab the id also covers its thin sides, and for a cabinet, a bin or a plinth it covers the whole body.
* **`points3d.ply`** (`ReScene_points3d.tar`): points back-projected from the depth maps of the training views, with sRGB colour and normal, thinned to one point per 16 mm cell (35,000–92,000 points per scene); binary PLY with the fields x, y, z, nx, ny, nz, red, green, blue read by 3D Gaussian Splatting. Points on glass and water lie on that surface and carry the colour seen through it. It is an optional initialisation built from ground-truth depth: for comparisons with methods that start from random points, delete it (3DGS loaders then create 100,000 random points in [-1.3, 1.3]^3, which hold every scene). It replaces the random `points3d.ply` that ten basic scene archives contain.

## Environment maps

* Training illumination: `envmap3.exr`.
* Relighting: `envmap6.exr`, `envmap12.exr` and `envmap21.exr` … `envmap26.exr`.
* Maps 21–26 are in `ReScene_envmaps_21-26.tar`. They are Poly Haven HDRIs (CC0), resampled to 1024 x 2048 and scaled to a solid-angle-weighted mean luminance of 0.5.
* Maps 3, 6 and 12 are the maps of PhySG / Synthetic4Relight and are not redistributed here; get them from the InvRender repository: <https://github.com/zju3dv/InvRender/tree/main/code/envmaps>. `envmap3.exr` is also in the PhySG repository (MIT License, <https://github.com/Kai-46/PhySG/tree/main/code/envmaps>); `envmap6.exr` and `envmap12.exr` are under the license of the InvRender repository.

## Reading the data

[`load_view.py`](load_view.py) (numpy, opencv-python) reads one view into numpy arrays and projects the rectangles of `gt_planes.npy` into it:

    import numpy as np
    from load_view import load_view, project_rects
    v = load_view("bath", 7)                     # image, alpha, normal, depth (NaN in the background), refl, plane, c2w, K
    corners = project_rects(np.load("bath/gt_planes.npy"), v["c2w"], v["K"])   # (N, 4, 2) pixel corners of the front-facing rectangles

`python load_view.py bath 7` writes a visualisation of the view. OpenCV reads EXR only with `OPENCV_IO_ENABLE_OPENEXR=1` set before import, and returns channels in BGR order; `load_view` handles both.

## Credits

All third-party assets are from [Poly Haven](https://polyhaven.com) and are CC0.

**Environment maps** (resampled to 1024 x 2048, scaled to a solid-angle-weighted mean luminance of 0.5)

| Map | Authors |
|---|---|
| envmap21: [Studio Small 08](https://polyhaven.com/a/studio_small_08) | Sergej Majboroda |
| envmap22: [Lebombo](https://polyhaven.com/a/lebombo) | Greg Zaal |
| envmap23: [Venice Sunset](https://polyhaven.com/a/venice_sunset) | Greg Zaal |
| envmap24: [Kloofendal 48d Partly Cloudy (Pure Sky)](https://polyhaven.com/a/kloofendal_48d_partly_cloudy_puresky) | Greg Zaal, Jarod Guest |
| envmap25: [Overcast Soil (Pure Sky)](https://polyhaven.com/a/overcast_soil_puresky) | Jarod Guest, Sergej Majboroda |
| envmap26: [Shanghai Bund](https://polyhaven.com/a/shanghai_bund) | Greg Zaal |
| picture in the frames: [Spruit Sunrise](https://polyhaven.com/a/spruit_sunrise) | Greg Zaal |

<details>
<summary><b>Models</b> (96)</summary>

| Model | Authors |
|---|---|
| [Adjustable Wrench](https://polyhaven.com/a/adjustable_wrench) | Mateusz Sadek |
| [Alarm Clock 01](https://polyhaven.com/a/alarm_clock_01) | Yann Kervran, James Ray Cock |
| [All Purpose Cleaner](https://polyhaven.com/a/all_purpose_cleaner) | Kuutti Siitonen |
| [American Football](https://polyhaven.com/a/american_football) | Riley Queen |
| [Antique Ceramic Vase 01](https://polyhaven.com/a/antique_ceramic_vase_01) | James Ray Cock |
| [Bananas](https://polyhaven.com/a/bananas) | Alexander Shulha |
| [Baseball 01](https://polyhaven.com/a/baseball_01) | Rico Cilliers |
| [Bench Vice 01](https://polyhaven.com/a/bench_vice_01) | Yann Kervran, Antanas Kep |
| [Binder Notebook](https://polyhaven.com/a/binder_notebook) | DaDrood |
| [Binoculars](https://polyhaven.com/a/binoculars) | Derek Wight |
| [Bleach Bottle](https://polyhaven.com/a/bleach_bottle) | James Ray Cock |
| [Book Encyclopedia Set 01](https://polyhaven.com/a/book_encyclopedia_set_01) | John Malcolm |
| [Boombox](https://polyhaven.com/a/boombox) | Thomas Paul Mouilleron |
| [Brass Candleholders](https://polyhaven.com/a/brass_candleholders) | Tina |
| [Brass Goblets](https://polyhaven.com/a/brass_goblets) | Tina |
| [Brass Pan 01](https://polyhaven.com/a/brass_pan_01) | Rico Cilliers |
| [Brass Vase 01](https://polyhaven.com/a/brass_vase_01) | Rico Cilliers |
| [Calathea Orbifolia 01](https://polyhaven.com/a/calathea_orbifolia_01) | Rob Tuytel, Rico Cilliers |
| [Camera 01](https://polyhaven.com/a/Camera_01) | Rajil Jose Macatangay |
| [Carrot Cake](https://polyhaven.com/a/carrot_cake) | Greg Zaal, James Ray Cock |
| [Carved Wooden Elephant](https://polyhaven.com/a/carved_wooden_elephant) | Greg Zaal |
| [Cassette Player](https://polyhaven.com/a/cassette_player) | Oday Abuzaeed |
| [Ceramic Vase 01](https://polyhaven.com/a/ceramic_vase_01) | James Ray Cock |
| [Ceramic Vase 02](https://polyhaven.com/a/ceramic_vase_02) | James Ray Cock |
| [Ceramic Vase 03](https://polyhaven.com/a/ceramic_vase_03) | James Ray Cock |
| [Chess Set](https://polyhaven.com/a/chess_set) | Riley Queen |
| [Circuit Board](https://polyhaven.com/a/circuit_board) | Benny Weimer |
| [Clipboard](https://polyhaven.com/a/clipboard) | ProgrammerOnCoffee |
| [Concrete Cat Statue](https://polyhaven.com/a/concrete_cat_statue) | Rico Cilliers, Riley Queen |
| [Croissant](https://polyhaven.com/a/croissant) | Greg Zaal, Dario Barresi |
| [Cross Pein Hammer](https://polyhaven.com/a/cross_pein_hammer) | Tics |
| [Desk Lamp Arm 01](https://polyhaven.com/a/desk_lamp_arm_01) | Yann Kervran, Kuutti Siitonen |
| [Drill 01](https://polyhaven.com/a/Drill_01) | Fernando Quinn |
| [Fern 02](https://polyhaven.com/a/fern_02) | Rob Tuytel, Rico Cilliers |
| [Fishermans Hat](https://polyhaven.com/a/fishermans_hat) | PierreB3D |
| [Food Apple 01](https://polyhaven.com/a/food_apple_01) | Oliver Harries |
| [Food Pomegranate 01](https://polyhaven.com/a/food_pomegranate_01) | Oliver Harries |
| [Football](https://polyhaven.com/a/football) | Amal Kumar |
| [Gamepad](https://polyhaven.com/a/gamepad) | Josh Dean |
| [Garden Gloves 01](https://polyhaven.com/a/garden_gloves_01) | Satyaki Mandal |
| [Garden Gnome](https://polyhaven.com/a/garden_gnome) | Bhargav Kubal |
| [Hamburger Buns](https://polyhaven.com/a/hamburger_buns) | Alexander Shulha |
| [Hand Plane No4](https://polyhaven.com/a/hand_plane_no4) | Satyaki Mandal |
| [Industrial Microscope](https://polyhaven.com/a/industrial_microscope) | Lukas Walzer |
| [Jug 01](https://polyhaven.com/a/jug_01) | Kuutti Siitonen |
| [Korean Fire Extinguisher 01](https://polyhaven.com/a/korean_fire_extinguisher_01) | UM JOORIN |
| [Lemon](https://polyhaven.com/a/lemon) | Kuutti Siitonen |
| [Life Jacket](https://polyhaven.com/a/life_jacket) | PierreB3D |
| [Lubricant Spray](https://polyhaven.com/a/lubricant_spray) | James Ray Cock |
| [Magnifying Glass 01](https://polyhaven.com/a/magnifying_glass_01) | Nazar Borodavka |
| [Mantel Clock 01](https://polyhaven.com/a/mantel_clock_01) | Yann Kervran, Rico Cilliers |
| [Marble Bust 01](https://polyhaven.com/a/marble_bust_01) | Rico Cilliers |
| [Measuring Tape 01](https://polyhaven.com/a/measuring_tape_01) | Kuutti Siitonen |
| [Medical Tape](https://polyhaven.com/a/medical_tape) | Miroslav Turura |
| [Metal Jug](https://polyhaven.com/a/metal_jug) | Anzor Lezhava |
| [Metal Stool 01](https://polyhaven.com/a/metal_stool_01) | Ulan Cabanilla |
| [Modified Thermos](https://polyhaven.com/a/modified_thermos) | Alex Weber |
| [Multi Cleaner Bottle](https://polyhaven.com/a/multi_cleaner_bottle) | James Ray Cock |
| [Office Notepads](https://polyhaven.com/a/office_notepads) | Ulan Cabanilla |
| [Oil Tin](https://polyhaven.com/a/oil_tin) | Niklas |
| [Pachira Aquatica 01](https://polyhaven.com/a/pachira_aquatica_01) | Rob Tuytel, Rico Cilliers |
| [Planter Pot Clay](https://polyhaven.com/a/planter_pot_clay) | Amal Kumar |
| [Plastic Thermos](https://polyhaven.com/a/plastic_thermos) | PierreB3D |
| [Pliers](https://polyhaven.com/a/pliers) | PierreB3D |
| [Plunger](https://polyhaven.com/a/plunger) | James Ray Cock |
| [Pocket Watch](https://polyhaven.com/a/pocket_watch) | PierreB3D |
| [Postcard Set 01](https://polyhaven.com/a/postcard_set_01) | James Ray Cock, Jurita Burger |
| [Pot Enamel 01](https://polyhaven.com/a/pot_enamel_01) | Kuutti Siitonen |
| [Potted Plant 01](https://polyhaven.com/a/potted_plant_01) | Rico Cilliers |
| [Potted Plant 02](https://polyhaven.com/a/potted_plant_02) | Rico Cilliers |
| [Potted Plant 04](https://polyhaven.com/a/potted_plant_04) | James Ray Cock |
| [Retro Multimeter](https://polyhaven.com/a/retro_multimeter) | elli moeller |
| [Round Spectacles](https://polyhaven.com/a/round_spectacles) | Sean Buckley |
| [Rubber Boots](https://polyhaven.com/a/rubber_boots) | L |
| [Rubber Duck Toy](https://polyhaven.com/a/rubber_duck_toy) | Plat251 |
| [Screwdrivers 02](https://polyhaven.com/a/screwdrivers_02) | BKS |
| [Small Oil Can 01](https://polyhaven.com/a/small_oil_can_01) | Raven van de Werken |
| [Spray Paint Bottles](https://polyhaven.com/a/spray_paint_bottles) | James Ray Cock |
| [Stationery Supplies](https://polyhaven.com/a/stationery_supplies) | Mateusz Sadek |
| [Strawberry Chocolate Cake](https://polyhaven.com/a/strawberry_chocolate_cake) | Kuutti Siitonen |
| [Tea Set 01](https://polyhaven.com/a/tea_set_01) | James Ray Cock, Rico Cilliers, Jurita Burger |
| [Throw Pillows 01](https://polyhaven.com/a/throw_pillows_01) | Serhii Khromov |
| [Trashbag](https://polyhaven.com/a/trashbag) | Benny Weimer |
| [Vintage Electric Kettle](https://polyhaven.com/a/vintage_electric_kettle) | SV Garip |
| [Vintage Microscope](https://polyhaven.com/a/vintage_microscope) | Luis José Fernández Rodríguez |
| [Vintage Oil Lamp](https://polyhaven.com/a/vintage_oil_lamp) | Monsta3D |
| [Vintage Stapler](https://polyhaven.com/a/vintage_stapler) | Mateusz Sadek |
| [Watering Can Metal 01](https://polyhaven.com/a/watering_can_metal_01) | Charles Nderitu |
| [Wet Floor Sign 01](https://polyhaven.com/a/WetFloorSign_01) | Fran Calvente |
| [Wicker Basket 01](https://polyhaven.com/a/wicker_basket_01) | Kuutti Siitonen |
| [Wine Bottles 01](https://polyhaven.com/a/wine_bottles_01) | Rico Cilliers, Jurita Burger |
| [Wooden Bowl 01](https://polyhaven.com/a/wooden_bowl_01) | Oliver Harries |
| [Wooden Bucket 01](https://polyhaven.com/a/wooden_bucket_01) | James Ray Cock |
| [Wooden Candlestick](https://polyhaven.com/a/wooden_candlestick) | Josh Dean |
| [Wooden Cutting Board](https://polyhaven.com/a/wooden_cutting_board) | Kuutti Siitonen |
| [Wooden Stool 01](https://polyhaven.com/a/wooden_stool_01) | Kuutti Siitonen |

</details>

<details>
<summary><b>Textures</b> (22)</summary>

| Texture | Authors |
|---|---|
| [Coated Pine](https://polyhaven.com/a/coated_pine) | Charlotte Baglioni, Rico Cilliers |
| [Concrete Floor Painted](https://polyhaven.com/a/concrete_floor_painted) | Rob Tuytel |
| [Dark Wood](https://polyhaven.com/a/dark_wood) | Dario Barresi, Dimitrios Savva, Rico Cilliers |
| [Denim Fabric](https://polyhaven.com/a/denim_fabric) | Rob Tuytel |
| [Dirty Carpet](https://polyhaven.com/a/dirty_carpet) | Rohit Seervi |
| [Floor Tiles 06](https://polyhaven.com/a/floor_tiles_06) | Rob Tuytel |
| [Granite Tile](https://polyhaven.com/a/granite_tile) | Charlotte Baglioni |
| [Interior Tiles](https://polyhaven.com/a/interior_tiles) | Charlotte Baglioni |
| [Laminate Floor 02](https://polyhaven.com/a/laminate_floor_02) | Dario Barresi, Charlotte Baglioni |
| [Long White Tiles](https://polyhaven.com/a/long_white_tiles) | Jenelle van Heerden, Sergej Majboroda |
| [Marble 01](https://polyhaven.com/a/marble_01) | Rob Tuytel |
| [Marble Tiles](https://polyhaven.com/a/marble_tiles) | Charlotte Baglioni |
| [Oak Veneer 01](https://polyhaven.com/a/oak_veneer_01) | Jenelle van Heerden |
| [Plank Flooring 02](https://polyhaven.com/a/plank_flooring_02) | Dario Barresi, Dimitrios Savva |
| [Plywood](https://polyhaven.com/a/plywood) | Rob Tuytel |
| [Quatrefoil Jacquard Fabric](https://polyhaven.com/a/quatrefoil_jacquard_fabric) | colormass, Rico Cilliers |
| [Rough Linen](https://polyhaven.com/a/rough_linen) | colormass, Rico Cilliers |
| [Rubber Tiles](https://polyhaven.com/a/rubber_tiles) | Amal Kumar |
| [Velour Velvet](https://polyhaven.com/a/velour_velvet) | colormass, Rico Cilliers |
| [Walnut Veneer](https://polyhaven.com/a/walnut_veneer) | Jenelle van Heerden |
| [Wood Table 001](https://polyhaven.com/a/wood_table_001) | Dimitrios Savva, Rico Cilliers |
| [Wool Boucle](https://polyhaven.com/a/wool_boucle) | colormass, Rico Cilliers |

</details>

**Other**

* Rendering: [Blender](https://www.blender.org) 4.2 LTS, Cycles.
* Layout and maps 3, 6, 12: Y. Zhang, J. Sun, X. He, H. Fu, R. Jia, and X. Zhou, “Modeling indirect illumination for inverse rendering,” CVPR 2022 (Synthetic4Relight); K. Zhang, F. Luan, Q. Wang, K. Bala, and N. Snavely, “PhySG: Inverse rendering with spherical Gaussians for physics-based material editing and relighting,” CVPR 2021.

## Citation

    @misc{ji2026rescene,
      author       = {Sunghoon Ji},
      title        = {{ReScene}: Relightable and Reflective Synthetic Dataset},
      year         = {2026},
      howpublished = {\url{https://huggingface.co/datasets/jikeho/ReScene}}
    }

## License

The rendered images, cameras and annotations are released under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); attribute them to Sunghoon Ji (ReScene) when you use them. `load_view.py` is released under the MIT License (`LICENSE`). The Poly Haven assets are CC0.
