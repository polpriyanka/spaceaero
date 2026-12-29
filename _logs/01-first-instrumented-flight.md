---
layout: article
title: "Log 01: My first instrumented rocket flight"
date: 2026-11-21
number: 1
tags: [alpha iii, openrocket, flight data]
summary: "My first instrumented flight with an Estes Alpha III and A8-3 motor. Comparing simulation predictions with flight observations and investigating how additional payload mass affects performance."
---

SpaceAero was already underway when Starship Flight 15 achieved the first tower catch of an orbital upper stage on November 14, 2026. Watching that flight reinforced why I started this project. Real progress comes from measuring what actually happens and learning from the data.

SpaceAero is my high-school rocketry project. The goal is to design, build, fly, and log real flight data (altitude, acceleration, and recovery), then share the full process so other students can learn from it too.

**Correction note (December 28, 2026):** The predicted and recorded altitude figures and the ascent time in this log come from my original flight records and are being reviewed against the original OpenRocket simulation and sensor files. A follow-up log will look more closely at how the added payload mass affects the altitude estimate.

## At a glance

| Parameter | Details |
|---|---|
| Rocket | Estes Alpha III with added payload bay |
| Motor | Estes A8-3 |
| Mass (no motor) | 48 g |
| Estimated launch mass | 63.6 g |
| Stability | Approximately 2.1 calibers |
| Original predicted apogee | 312 ft (pending verification) |
| Originally recorded apogee | 287 ft (pending verification) |
| Cost of first setup | $140 |

## Starting costs

Total spent for the first complete test setup was $140. This covered:

- Estes Alpha III rocket kit
- A8-3 motors and recovery wadding
- Basic altimeter and accelerometer
- Launch pad and controller

## Building the rocket

I chose the Estes Alpha III because it is simple and has enough space for a small sensor. Here is exactly what I did.

1. Assembled the rocket following the kit instructions.
2. Added a small payload bay and mounted the sensor with foam padding.
3. Weighed the finished rocket without a motor: 48 grams.
4. Found the center of gravity: 14.2 cm from the nose tip.
5. Checked stability in OpenRocket: approximately 2.1 calibers.
6. Selected an A8-3 motor for a low-altitude first flight.

## Simulation (OpenRocket)

Before flying, I ran a simulation in OpenRocket. These are the inputs recorded in my original notes. I still need to confirm whether the saved OpenRocket model included the additional mass of the payload bay and sensor.

| Parameter | Value |
|---|---|
| Rocket mass without motor | 48 g |
| Center of gravity | 14.2 cm from nose tip |
| Motor | Estes A8-3 |
| Atmospheric conditions | Sea-level atmosphere |
| Wind speed | Zero wind |

My original simulation notes listed the following predictions.

- Apogee: 312 feet
- Peak acceleration: approximately 11 to 12 g
- Time to apogee: approximately 4.1 seconds

A separate hand calculation using the A8-3's published maximum thrust suggested a higher peak acceleration. Using the manufacturer's published maximum thrust and estimated launch mass, I calculated the approximate peak upward acceleration using Newton's second law.

<div class="eqn">a = <span class="frac"><span class="num">F</span><span class="den">m</span></span> − g</div>
<div class="eqn">a = <span class="frac"><span class="num">10.70</span><span class="den">0.0636</span></span> − 9.81</div>
<div class="eqn">a = 158.43 m/s<sup>2</sup></div>
<div class="eqn">a ≈ 16 g</div>

This simplified calculation assumes the initial launch mass and ignores air resistance. The actual acceleration depends on how thrust and rocket mass change during the flight.

## Flight day

At the field I:

1. Packed the parachute with recovery wadding.
2. Loaded the A8-3 motor and igniter.
3. Launched on a calm day.
4. Recovered the rocket after a short drift of about 40 meters.
5. Downloaded the flight data and compared it to the simulation.

## Flight results

The following figures come from my original flight notes and are pending verification against the original simulation and sensor files.

| Measurement | Original OpenRocket prediction | Recorded flight | Difference |
|---|---|---|---|
| Apogee | 312 ft | 287 ft | -25 ft (-8.01%) |
| Peak acceleration | ~11 to 12 g | 11.4 g | Within predicted range |
| Time to apogee | ~4.1 s | 4.1 s | Same reported time |

## Analysis

### Apogee

Based on my original records, the rocket reached an altitude 25 feet below the simulation prediction.

<div class="eqn">Percentage difference = <span class="frac"><span class="num">Recorded − Predicted</span><span class="den">Predicted</span></span> × 100</div>
<div class="eqn">= <span class="frac"><span class="num">287 − 312</span><span class="den">312</span></span> × 100</div>
<div class="eqn">= −8.01%</div>

Based on my original flight notes, the recorded altitude was approximately 8% below the predicted altitude. Both figures remain under review.

My initial explanation was that light wind, weathercocking, launch rod friction and normal motor variation may have contributed to the difference.

However, when reviewing the calculations, I found another variable worth investigating, the mass of the rocket itself. The standard Estes Alpha III weighs approximately 34 grams. My modified rocket was listed at 48 grams without the motor.

| Configuration | Standard Alpha III | Modified Alpha III |
|---|---|---|
| Rocket mass | 34 g | 48 g |
| Motor mass | 15.6 g | 15.6 g |
| Estimated launch mass | 49.6 g | 63.6 g |

Standard launch mass:

<div class="eqn">34 + 15.6 = 49.6 g</div>

Modified launch mass:

<div class="eqn">48 + 15.6 = 63.6 g</div>

Percentage increase:

<div class="eqn"><span class="frac"><span class="num">63.6 − 49.6</span><span class="den">49.6</span></span> × 100 = 28.2%</div>

An additional 14 grams may seem small, but it represents a 28.2% increase in the estimated launch mass. I wanted to see how much those extra 14 grams could affect the flight. In [Log 02](/logs/02-how-much-difference-14-grams/), I compared two rocket masses using the same motor.

That made me question whether the original simulation accurately accounted for the additional weight of the payload bay and sensor. A preliminary check using published A8 motor thrust data produced a lower altitude estimate for the heavier configuration, but I need to verify the original simulation and altimeter records before drawing a conclusion.

### Peak acceleration

The recorded peak acceleration of 11.4 g fell within the original OpenRocket prediction of approximately 11 to 12 g. My simplified hand calculation suggested approximately 16 g. Several factors could contribute to this difference:

- The difference between instantaneous peak thrust and recorded acceleration.
- The sensor's sampling frequency.
- Vibration and sensor mounting.
- Differences in how gravity is accounted for.
- Changes in rocket mass during motor burn.

I would need the original acceleration readings and sensor specifications to determine which factors contributed most.

### Overall

The parachute deployed near apogee, the rocket landed safely, and the sensor returned flight data. Reviewing the results also showed me how important it is to check the assumptions behind a simulation before interpreting the difference between predicted and recorded performance.

## Next steps

For the next flight I will:

- Verify the original OpenRocket simulation and flight measurements.
- Investigate how the additional payload mass affects altitude.
- Evaluate the B6-4 motor for a higher-altitude flight.
- Try a firmer sensor mounting method.
- Work on reducing launch rod friction.
- Launch in the lightest wind possible.
- Calculate approximate velocity from the acceleration data.

## Why this project matters

Most student rocket projects only show the successful launches. The useful information is usually in the details and the differences between prediction and reality. SpaceAero exists to keep the full record of what I bought, what I built, what the numbers showed, and what I will change next.

**Long-term plan**

- Year 1: Reliable data logging and building experience, with NAR certification as a longer-term goal.
- Year 2: A larger scratch-built rocket with a recoverable payload.
- Competitions: Explore opportunities to participate in the American Rocketry Challenge and NASA TechRise.
- Local rocketry: Attend launches and learn from experienced members of the Central New Jersey Area Rocketry Society (CENJARS), NAR Section #698.

Starship Flight 15 showed what careful measurement can achieve at the highest level. SpaceAero is my attempt to apply the same approach at the high-school level: fly, measure, learn, and share the results.

## Sources

1. [Estes Industries: Alpha III Model Rocket Specifications](https://estesrockets.com/products/alpha-iii)
2. [Estes Industries: A8-3 Engine Specifications](https://estesrockets.com/products/a8-3-engines)
3. [National Association of Rocketry: Estes A8 Motor Certification and Static Test Data](https://www.thrustcurve.org/motors/cert/62e1472fd917b20004b6c82c/A8.pdf)
4. [OpenRocket: Rocket Flight Simulation Software](https://openrocket.info/)
5. [SpaceX: Starship Flight 15](https://www.spacex.com/launches/starship-flight-15)
6. [CENJARS: Central New Jersey Area Rocketry Society](https://cenjars.org/)
