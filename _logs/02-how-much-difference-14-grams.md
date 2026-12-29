---
layout: article
title: "Log 02: Investigating the Effect of Payload Mass on Rocket Altitude"
date: 2026-12-29
number: 2
published: true
tags: [alpha iii, a8-3, python, mass, flight data]
summary: "How much can 14 grams change a rocket's flight? My simplified Python model predicts a 42% reduction in peak altitude, with nearly 90% of the difference occurring after the motor stops producing thrust."
---

While reviewing the results from my first instrumented rocket flight, I noticed something I hadn't given much thought to when building the rocket.

The standard Estes Alpha III weighs approximately 34 grams. My modified rocket was listed at 48 grams without the motor after adding the payload bay, sensor and mounting materials.

A difference of 14 grams didn't seem particularly significant until I calculated how much it represented relative to the rocket's total launch mass.

That led me to a question.

How much altitude could a rocket lose by carrying an additional 14 grams?

Before conducting another flight, I wanted to investigate this using a computational model and some of the physics concepts I've been learning in school.

## At a glance

| Parameter | Details |
|---|---|
| Rocket | Estes Alpha III |
| Motor studied | Estes A8-3 |
| Standard rocket mass | 34 g |
| Modified rocket mass | 48 g |
| Additional mass | 14 g |
| Analysis method | Python computational simulation |
| Motor data | NAR published A8 thrust curve |
| Original project cost | $140 |
| Additional equipment required | $0 |
| Additional launches | 0 |

## Project costs

My original setup cost $140, which included the rocket kit, motors, recovery equipment, sensors, launch pad and controller.

This investigation didn't require another motor, additional equipment or a trip to the launch field.

| Project expenditure | Cost |
|---|---|
| Original rocket and testing equipment | $140 |
| Additional equipment for this investigation | $0 |
| Total recorded project expenditure | $140 |

One advantage of computational modeling is that I can investigate different configurations before spending money on additional equipment or flight tests.

Physical testing is still necessary, but simulations can help me decide which experiments are worth conducting.

## Reviewing my first flight

The question came from [my first instrumented flight](/logs/01-first-instrumented-flight/). My notes listed the modified rocket at 48 grams without the motor, 14 grams above the standard kit weight.

My original flight notes included the following information.

| Parameter | Original record |
|---|---|
| Rocket mass without motor | 48 g |
| Center of gravity | 14.2 cm from nose tip |
| Estimated stability | 2.1 calibers |
| Original predicted altitude | 312 ft |
| Originally recorded altitude | 287 ft |
| Reported time to apogee | 4.1 s |
| Reported peak acceleration | 11.4 g |

The original altitude and timing figures remain under review. I have kept them separate from the calculations in this investigation.

One of the questions that came out of that review was whether the additional mass of the payload had been accurately represented in the original simulation.

To understand how much that could matter, I decided to compare two different rocket masses while keeping the other model inputs the same.

## Setting up the computational model

For this investigation, I used published Estes A8 motor thrust data from the National Association of Rocketry (NAR).

A rocket motor produces different amounts of thrust throughout its burn. Using a thrust curve allows the model to account for these changes over time.

The simulation uses the following inputs.

| Parameter | Standard Alpha III | Modified Alpha III |
|---|---|---|
| Rocket mass without motor | 34 g | 48 g |
| Motor mass | 16.35 g | 16.35 g |
| Total launch mass | 50.35 g | 64.35 g |
| Propellant mass | 3.3 g | 3.3 g |
| Total impulse | 2.32 N·s | 2.32 N·s |
| Motor burn duration | 0.73 s | 0.73 s |
| Gravitational acceleration | 9.81 m/s&sup2; | 9.81 m/s&sup2; |

**A note on the motor specifications**

In Log 01, I used the manufacturer's published motor specifications for my initial calculations. For this investigation, I used the motor specifications included in the NAR A8 thrust-curve simulation file. The file lists a motor mass of 16.35 grams, compared with the manufacturer's 15.6 grams. This explains why the calculated increase in launch mass is 27.8% in this investigation and 28.2% in Log 01.

## How much heavier is the modified rocket?

The first calculation was to determine how much the additional mass changed the total launch mass.

Standard configuration:

<div class="eqn">34 + 16.35 = 50.35 g</div>

Modified configuration:

<div class="eqn">48 + 16.35 = 64.35 g</div>

Percentage increase in launch mass:

<div class="eqn"><span class="frac"><span class="num">64.35 &minus; 50.35</span><span class="den">50.35</span></span> &times; 100 = 27.8%</div>

Although the difference is only 14 grams, the modified rocket is approximately 27.8% heavier at launch in this model.

## The physics behind the simulation

The starting point for this investigation was Newton's second law.

<div class="eqn">F = ma</div>

Rearranging the equation gives:

<div class="eqn">a = <span class="frac"><span class="num">F</span><span class="den">m</span></span></div>

For a vertically ascending rocket, ignoring air resistance, the upward acceleration can be estimated using:

<div class="eqn">a = <span class="frac"><span class="num">T</span><span class="den">m</span></span> &minus; g</div>

Where:

- T is the thrust produced by the motor.
- m is the mass of the rocket at that instant.
- g is gravitational acceleration.

If two rockets experience the same thrust, the heavier rocket will have a lower acceleration.

However, the calculation becomes more interesting because both thrust and rocket mass change during the flight.

As the motor burns propellant, the rocket becomes lighter. At the same time, the thrust rises and falls according to the motor's thrust curve.

## Computational simulation

The Python model divides the powered portion of the flight into small time intervals of 0.0001 seconds.

At each interval, the model:

1. Determines the thrust from the published thrust curve.
2. Estimates the remaining propellant mass.
3. Calculates the rocket's acceleration.
4. Updates its vertical velocity.
5. Calculates the additional height gained.

The model assumes that propellant consumption follows the accumulated motor impulse.

The calculation continues until the motor stops producing thrust. This point is known as burnout.

For simplicity, both configurations assume:

- Vertical flight.
- Zero wind.
- No aerodynamic drag.
- No launch rod friction.
- No parachute deployment during ascent.

These assumptions allow me to isolate the effect of mass. They also limit how accurately the simulation represents an actual flight.

## Simulation results

| Measurement | Standard Alpha III | Modified Alpha III |
|---|---|---|
| Launch mass | 50.35 g | 64.35 g |
| Velocity at burnout | 40.69 m/s | 30.09 m/s |
| Height at burnout | 56.61 ft | 42.35 ft |
| Additional coasting height | 276.91 ft | 151.44 ft |
| Maximum modeled altitude | 333.52 ft | 193.79 ft |

These results are calculated estimates from a simplified Python model. They are independent of the original OpenRocket predictions and flight measurements.

![Stacked bar chart comparing powered ascent and coasting height for the standard and modified Alpha III configurations, both excluding aerodynamic drag.]({{ "/assets/log02/altitude-phases.png" | relative_url }})

*Figure 1. Comparison of powered ascent and coasting height for the standard and modified Alpha III configurations. Both simulations exclude aerodynamic drag.*

## Analysis

### Maximum altitude

The first difference I examined was the maximum altitude reached by each configuration.

<div class="eqn">333.52 &minus; 193.79 = 139.73 ft</div>

The percentage reduction in altitude was:

<div class="eqn"><span class="frac"><span class="num">333.52 &minus; 193.79</span><span class="den">333.52</span></span> &times; 100 = 41.9%</div>

In this simplified model, increasing the launch mass by 27.8% reduced the maximum altitude by approximately 41.9%.

### Burnout velocity

The standard configuration reached a velocity of 40.69 m/s at burnout, compared with 30.09 m/s for the modified configuration.

<div class="eqn"><span class="frac"><span class="num">40.69 &minus; 30.09</span><span class="den">40.69</span></span> &times; 100 &asymp; 26%</div>

Both configurations used the same motor, but the heavier rocket entered the coasting phase with approximately 26% less upward velocity.

### What happens after the motor stops burning?

This was the part of the investigation I found most interesting.

A rocket continues moving upward after its motor stops producing thrust. During this phase, gravity slows it down until its vertical velocity reaches zero at maximum altitude.

Using one of the kinematic equations from physics:

<div class="eqn">v<sub>f</sub><sup>2</sup> = v<sub>i</sub><sup>2</sup> + 2a&Delta;y</div>

At maximum altitude, the final vertical velocity is zero. Assuming gravity is the only acceleration during the coast:

<div class="eqn">0 = v<sub>i</sub><sup>2</sup> &minus; 2g&Delta;y</div>

Rearranging gives:

<div class="eqn">&Delta;y = <span class="frac"><span class="num">v<sub>i</sub><sup>2</sup></span><span class="den">2g</span></span></div>

Using the modified rocket's approximate burnout velocity:

<div class="eqn">&Delta;y = <span class="frac"><span class="num">30.09<sup>2</sup></span><span class="den">2(9.81)</span></span></div>

<div class="eqn">&Delta;y &asymp; 46.15 m</div>

This is approximately 151.4 feet of additional altitude after the motor stops burning.

The important part of this equation is that velocity is squared. A reduction in burnout velocity can therefore produce a much larger percentage reduction in coasting height.

### Where was the altitude lost?

I separated the flight into two phases to understand where the difference developed.

| Flight phase | Difference in altitude |
|---|---|
| Powered ascent | 14.26 ft |
| Coasting phase | 125.47 ft |
| Total difference | 139.73 ft |

The percentage of the altitude difference that developed during coasting was:

<div class="eqn"><span class="frac"><span class="num">125.47</span><span class="den">139.73</span></span> &times; 100 = 89.8%</div>

What surprised me was how small the altitude difference was when the motor stopped burning. At that point, the two rockets were only about 14 feet apart in height. By the time they reached their maximum altitudes, that difference had grown to almost 140 feet. Nearly 90% of the altitude difference in my model developed during the coasting phase.

The additional mass affected the rocket while the motor was burning, but the consequences of entering the coasting phase at a lower velocity continued throughout the rest of the ascent.

## Limitations

There are several limitations to this investigation.

- The model ignores aerodynamic drag.
- It assumes the rocket travels vertically.
- The motor thrust curve represents published test data rather than the specific motor used during my first flight.
- The additional payload could also change the rocket's aerodynamic characteristics and center of gravity.
- The original rocket mass and flight records still require verification.
- The 14-gram difference is based on the manufacturer's listed rocket mass and my original build notes. I haven't yet measured how much of that difference comes from the sensor, payload bay, mounting materials or variations in construction.

The calculated altitudes should therefore be interpreted as estimates under simplified conditions.

The results demonstrate how sensitive the model is to additional mass. They do not establish the actual altitude of my first flight or explain the original discrepancy by themselves.

## What this means for my rocket

The reason for adding a sensor was to collect more information about the flight. However, carrying that sensor also adds mass, which can affect the performance I'm trying to measure.

That creates an engineering trade-off.

A heavier instrument package may provide more useful data, while a lighter configuration may allow the rocket to reach a greater altitude.

For my project, collecting reliable measurements is one of the main objectives. Reaching the highest possible altitude is only one consideration.

I need to think about how much additional information each component provides compared with the mass and cost it adds.

## Next steps

For the next stage of this project, I plan to:

- Verify the rocket's mass with and without the motor.
- Weigh the payload bay, sensor and mounting materials separately.
- Review the original OpenRocket configuration.
- Compare both mass configurations in OpenRocket.
- Investigate the effect of aerodynamic drag on the calculated altitude.
- Compare the computational results with verified experimental flight data.
- Record the additional cost of each future flight.

## Why this investigation matters

When I started building my rocket, 14 grams seemed like a relatively small amount of additional weight.

Working through these calculations helped me understand why aerospace engineers pay so much attention to the mass of individual components.

For my next build, I want to compare three things when selecting a sensor: its weight, its cost and the quality of the data it provides. A lighter sensor might improve flight performance, but would it provide the measurements I need? And how much would it cost to save a few grams?

These are the kinds of decisions that make me interested in both aerospace engineering and engineering economics.

## Simulation files

The Python model and calculated results are available for anyone interested in reviewing the calculations or reproducing the comparison.

- [Python simulation script]({{ "/assets/log02/simulation.py" | relative_url }})
- [Simulation results (CSV)]({{ "/assets/log02/model.csv" | relative_url }})

## Sources

1. [Estes Industries: Alpha III Model Rocket Specifications](https://estesrockets.com/products/alpha-iii)
2. [Estes Industries: A8-3 Engine Specifications](https://estesrockets.com/products/a8-3-engines)
3. [National Association of Rocketry: Estes A8 Motor Certification and Thrust Data](https://www.thrustcurve.org/motors/cert/62e1472fd917b20004b6c82c/A8.pdf)
4. [OpenRocket: Rocket Flight Simulation Software](https://openrocket.info/)
5. [SpaceAero: Log 01, My First Instrumented Rocket Flight]({% link _logs/01-first-instrumented-flight.md %})
