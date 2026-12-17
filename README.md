# A Friendly Robot Trying to Bake Bread

[![make.fun bounty](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/masaji129980-crypto/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef-entry/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/masaji129980-crypto/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef-entry/reward.svg)

Entry for the [make.fun bounty: One Image — A Friendly Robot Trying to Bake Bread](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef).

## The picture

A tiny, earnest kitchen robot — mint-teal body, flour-dusted chef hat worn
slightly askew, big hopeful eyes looking up at its own creation, blushing
cheeks and a proud little smile — presents the loaf it just baked: a
hilariously lopsided sourdough with a tall bulge on one side and a droopy,
sagging tail on the other, scored with slashes, dusted with flour, and
already shedding crumbs. A speech bubble says it all: **"Ta-da!"**

The joke is one clean idea, readable at a glance: the robot is bursting
with pride over a loaf that came out completely wonky — and it could not
be happier about it.

The scene is a warm, family-friendly kitchen: cream walls, a sunny window,
a shelf with jam and honey jars and a little plant, a wooden counter with
a bowl of flour, a rolling pin, and puffs of flour still hanging in the air.

## How it is made

`main.py` (stdlib + Pillow only) draws the whole 1024×1024 picture
entirely in code — no borrowed or composited images. Every shape is a
Pillow primitive: the wall gradient, the shelf and jars, the robot's dome
head, face screen, eyes, smile, blush, antenna, chef hat, apron and red
boots, and the parametric lopsided loaf (a 72-point blob whose left side
bulges tall and whose right side droops flat), rotated a few degrees for a
comic lean. Flour dust is scattered with a fixed random seed, so the
picture is identical on every run.

Run it exactly as the grader does:

```sh
python3 -P -s main.py
```

It writes the picture to `/output/entry.png` (1024×1024 PNG, well under
the 1 MiB cap) in about a second.
