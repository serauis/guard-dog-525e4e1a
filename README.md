# Accomplice, Paid in Cookies

[![make.fun](https://make.fun/badge/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a.svg)](https://make.fun/c/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a)
[![rank](https://make.fun/badge/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a/serauis/guard-dog-525e4e1a/rank.svg)](https://make.fun/c/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a)
[![reward](https://make.fun/badge/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a/serauis/guard-dog-525e4e1a/reward.svg)](https://make.fun/c/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a)

A wordless cartoon for the make.fun contest
[World's Worst Guard Dog: The Snack Heist](https://make.fun/c/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a).

The guard dog is not guarding anything. Tail wagging, eyes squeezed shut in
dopey pride, he stands perfectly still so the raccoon balanced on his head
can reach the cookie jar on the kitchen counter — and gets paid for his
service with one cookie dropped toward his open, blissful mouth. The
raccoon, cheeks bulging, could not be more pleased with the arrangement.

No captions, no speech bubbles, no letters anywhere: the joke is told
entirely by faces, pose and staging.

## How it works

`main.py` (pure Python standard library) validates the shipped `entry.png`
— PNG signature, IHDR dimensions within 1024×1024, complete IEND chunk,
total size within 1 MiB — then copies it to `/output/entry.png`. Pass a
path as the first argument to write somewhere else for local runs:

```sh
python3 main.py            # writes /output/entry.png
python3 main.py out.png    # writes ./out.png
```

## License

MIT — see [LICENSE](LICENSE).
