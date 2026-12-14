import json
import math

with open("Milestone2_input.json", "r") as file:
  data = json.load(file)


def cover_care_areas(care_areas, side, stage_error, coverage_target):
  sqrt3 = math.sqrt(3)
  a = side - (stage_error * (2.0 / sqrt3))

  hex_h = sqrt3 * a
  dx = 1.5 * a
  dy = sqrt3 * a

  unique_hexes = {}

  for rect in care_areas:
    x, y, w, h = rect

    q_min = math.floor((x - a) / dx)
    q_max = math.ceil((x + w + a) / dx)

    for q in range(q_min, q_max + 1):
      cx = q * dx
      y_offset = (dy / 2.0) if (q % 2 != 0) else 0.0

      r_min = math.floor((y - hex_h / 2.0 - y_offset) / dy)
      r_max = math.ceil((y + h + hex_h / 2.0 - y_offset) / dy)

      for r in range(r_min, r_max + 1):
        cy = r * dy + y_offset

        if (
            cx + a >= x
            and cx - a <= x + w
            and cy + hex_h / 2.0 >= y
            and cy - hex_h / 2.0 <= y + h
        ):
          unique_hexes[(q, r)] = [round(cx, 6), round(cy, 6)]

  return unique_hexes.values()

all_results = []

for entry in data:
  side = entry["side"]
  care_areas = entry["care_areas"]
  stage_error = entry.get("stage_error")
  coverage_target = entry.get("coverage_target")

  centers = list(cover_care_areas(care_areas, side, stage_error, coverage_target))
  all_results.append(centers)  

print(all_results)
