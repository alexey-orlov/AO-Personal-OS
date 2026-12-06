# Y Combinator — Inside The Startup Connecting Bluetooth To Space

_source: youtube · channel: Y Combinator · published: 2026-12-04_
_video: https://www.youtube.com/watch?v=O2NZbIlHUB4_
_guests: Alex Haro (Hubble Network), Ben Wild (Hubble Network), Patrick Patel (LevelCon)_
_captured: 2026-12-06 (Path A) · digest run 20261205T1302_

## Summary
A profile of Hubble Network, founded by Alex Haro (Life360 co-founder) and Ben Wild (ioTera, which became part of Amazon Sidewalk), which lets ordinary off-the-shelf Bluetooth chips talk directly to satellites. The throughline is that the main barrier was psychological: everyone assumed Bluetooth is short-range, but by changing the protocol, not the hardware, and building powerful phased-array receivers in orbit, they made it work. That cuts connected-device costs roughly tenfold and opens up tracking and sensing for billions of cheap objects. The company went from weather-balloon experiments to a $1.6B valuation.

## Insights extracted (6)

- `pi-O2NZbIlHUB4-01` — **Hubble whispers slowly and repeats itself instead of yelling louder** → theme [Orbital compute & earth observation](../../themes/orbital-compute-and-earth-observation.md)
  - detail: Cellular and satellite networks overcome distance by transmitting at high power. Alex compares this to yelling across a crowded dinner party: it drains energy and makes everyone else yell too. Hubble instead transmits at normal Bluetooth power but talks slower and repeats itself, so more energy goes into each bit. In orbit, thousands of antenna elements doing digital beamforming act like a 'magnifying glass' on the whisper. That is why the founders claim it is about 10x less power-hungry and 10x cheaper than LTE, its closest competitor.
  - anchor: "the way that they solve the harder physics problems is by yelling" · t=396 · [▶ 6:36](https://www.youtube.com/watch?v=O2NZbIlHUB4&t=396)

- `pi-O2NZbIlHUB4-02` — **Same Bluetooth hardware, different protocol: trading throughput for range** → theme [Orbital compute & earth observation](../../themes/orbital-compute-and-earth-observation.md)
  - detail: Bluetooth is both a chip and a protocol, and Hubble only changes the protocol. Cutting the data rate from 1 megabit per second to a few hundred bits per second puts more than 1,000x more energy into each bit. That is just enough to reach a satellite, where a phased-array antenna concentrates the signal like a telescope. The trade-off is a standard payload of about 13 bytes, enough for temperature, pressure, sensor readings or location. The bet is that billions of devices need nothing more.
  - anchor: "Bluetooth has two different meanings. It's [music] both the hardware itself" · t=459 · [▶ 7:39](https://www.youtube.com/watch?v=O2NZbIlHUB4&t=459)

- `pi-O2NZbIlHUB4-03` — **The biggest obstacle was a psychological belief, not physics** → theme [Deep tech, hardware & industrial founders](../../themes/deep-tech-and-industrial-founders.md)
  - detail: Customers and investors kept saying, 'my headphones barely work when I leave my room,' because they equated Bluetooth with short range. Alex's own first reaction to Ben's pitch was 'there's no freaking way.' To prove the physics, they needed a 500 km line-of-sight test, and no two points on Earth's surface are that far apart in line of sight. So they launched a weather balloon from Sacramento to 100,000 ft and picked up the signal in Bakersfield, about 400 km away. Even after that, Microsoft passed on the Series A and they collected far more noes than yeses.
  - anchor: "People just always associated the Bluetooth radio with short range connectivity." · t=159 · [▶ 2:39](https://www.youtube.com/watch?v=O2NZbIlHUB4&t=159)

- `pi-O2NZbIlHUB4-04` — **Satellites alone can't win; a phone-based terrestrial layer is essential** → theme [Orbital compute & earth observation](../../themes/orbital-compute-and-earth-observation.md)
  - detail: No satellite signal reaches deep basements, tunnels or dense structures. Hubble covers those gaps through a deal with Life360, Alex's previous company and its anchor customer, which scans for Hubble devices across 100 million+ smartphones acting as gateways. Combining both layers gives global coverage the founders say no one else can match. The phone network is also where most current revenue comes from, about $10M a year, while only 4 commercial satellites are in orbit.
  - anchor: "Life316 now is scanning for Hubble through its 100 million plus" · t=1010 · [▶ 16:50](https://www.youtube.com/watch?v=O2NZbIlHUB4&t=1010)

- `pi-O2NZbIlHUB4-05` — **Knocking a zero off device cost explodes the addressable market** → theme [Orbital compute & earth observation](../../themes/orbital-compute-and-earth-observation.md)
  - detail: LevelCon CTO Patrick Patel explains that incumbent satellite solutions for tank monitoring need big batteries and antennas and are expensive and power-hungry. With Hubble, a device can run on a coin cell. A $200 monitoring or tracking product can become about $20 at scale, so assets that were never worth tracking suddenly become addressable. Examples range from oil, gas and agriculture tanks in areas without cellular coverage to grain-of-rice-sized trackers on monarch butterflies.
  - anchor: "you can literally knock a zero off the upfront cost" · t=1186 · [▶ 19:46](https://www.youtube.com/watch?v=O2NZbIlHUB4&t=1186)

- `pi-O2NZbIlHUB4-06` — **Own only the phased array; outsource the satellite bus** → theme [Deep tech, hardware & industrial founders](../../themes/deep-tech-and-industrial-founders.md)
  - detail: Neither founder had a satellite background, so they treated the constellation as a capital-efficiency engineering problem. They decided their real intellectual property is the phased array, which they design, build and test in Seattle. Vendors build the satellite buses. Early testing was scrappy, with industrial freezers fitted with heaters standing in for thermal chambers. The first two satellites launched in March 2024 on a SpaceX mission, about a year and a half after starting. The plan is 64 satellites by 2029, including 500 kg satellites with 2,000 antennas meant to support 10 billion devices at roughly 100 m location accuracy.
  - anchor: "our true kind of secret and IP and trade secrets" · t=783 · [▶ 13:03](https://www.youtube.com/watch?v=O2NZbIlHUB4&t=783)

_Provenance archive — generated, never hand-edited. Theme pages are the curated view._
