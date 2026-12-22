More than half the world's countries and territories had their hottest year on record in the 12 months to November 2024: 125 of the 224 with up-to-date figures from the UN's Food and Agriculture Organization (FAO). Its records start in 1961 for most. This dataset shows how much warmer or cooler each country's land has been than its own 1951–1980 average, by year and month. Over the latest ten years, the world's land was about 1.6°C warmer than it was then.

Updated annually, after FAO's spring release (see Upkeep). The newest year is 2025.

## What stands out

- **Nowhere has been below its old average lately.** In every year since 2022, all the countries and territories with data have been warmer than their 1951–1980 average.
- **Eastern Europe tops the country list.** Over 2016–2025 Belarus and Russia were each about 2.4°C warmer than in 1951–1980, followed by Lithuania, Estonia and Latvia.
- **Svalbard is far ahead of everyone.** The Norwegian Arctic islands, listed with Jan Mayen, were about 3.5°C warmer over 2016–2025 than in 1951–1980, more than twice the figure for the world's land.
- **India has warmed by about 1°C.** On the same ten-year measure, only Argentina among the G20 countries has warmed less. Germany and France have both passed 2°C.

## Data

- `data/summary.csv`: one row per country or territory, with the change in 2025, the 2016–2025 average, and the hottest year. Start here.
- `data/countries.csv`: one row per country or territory and year, with `temperature_change` in °C and `months_with_data`.
- `data/countries-monthly.csv`: the same by month. Join on `country`.
- `data/regions.csv`: the world, continents, subregions and groups such as the EU, by year. It also has "China" as a whole; the country files list mainland China, Hong Kong, Macao and Taiwan separately, as FAO does.
- `data/former-states.csv`: the USSR, Yugoslavia, Czechoslovakia and others that no longer exist, by year. The countries that replaced them start in the 1990s or later in the country files.

`un_member` marks the 193 United Nations member states, so you can leave out territories.

## Caveats

- **This is change, not temperature.** It says nothing about how hot a country is.
- **Not comparable with the 1.5°C limit.** That counts from pre-industrial times and includes the oceans. These figures count from 1951–1980 and cover only land, which warms faster.
- **The year runs from December to November.** The 2025 figure covers December 2024 to November 2025. For 1961, December is missing. It matters for records: counted by calendar year, 2024 is the hottest for 109 of the 224 places, just under half.
- **"Hottest on record" means in FAO's series.** National weather services use their own stations and longer records, and may name a different year. For 35 of the 224 places the series starts after 1961, for South Sudan in 2012.
- **Small places borrow from their neighbours.** FAO uses weather stations up to 250 km away, so some places share the same figures but count separately, such as Antigua and Montserrat, or Hong Kong and Macao.
- **Some series stop early.** Singapore, Yemen, Rwanda, Burundi and 11 other places have no figure for 2025. Missing values are blank.
- **FAO's "Europe" includes all of Russia**, Siberia too.
- **The world figure is FAO's own.** It averages countries by area and runs a little higher than NASA's land series.

For the whole planet since 1880, oceans included, see [NASA's global temperature anomalies](https://datahub.io/core/global-temp-anomalies).

## Source and licence

Source: FAO. 2026. [FAOSTAT: Temperature change on land](https://www.fao.org/faostat/en/#data/ET). Accessed on 23 December 2026. Licence: CC-BY-4.0. FAO calculates it from [NASA's GISTEMP analysis](https://data.giss.nasa.gov/gistemp/) ([method](https://files-faostat.fao.org/production/ET/ET_e.pdf)). The file as downloaded is in [`archive/`](https://github.com/datasets/temperature-change-by-country/tree/main/archive).

Licence: CC BY 4.0. FAO's [database terms](https://www.fao.org/contact-us/terms/db-terms-of-use/en/) say: "Unless specified otherwise in their metadata or webpage, all datasets disseminated through FAO corporate statistical databases (see examples in Annex 1) are licensed under the Creative Commons Attribution-4.0 International licence (CC BY 4.0)". That is "as complemented by" further terms, which ask for the credit above, rule out suggesting FAO's endorsement and add: "Datasets shall not be used for or in conjunction with the promotion of a commercial enterprise and/or its product(s) or services (s)". Reshaped by DataHub, with ten-year averages and hottest years worked out here; FAO does not endorse this copy.

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/temperature-change-by-country/blob/main/.github/workflows/update.yml) downloads FAO's file in April, May, June and September. FAO updates it once a year, last on 1 April 2026. The build stops if the columns or the list of areas change, a year is missing from the world series, or a yearly figure doesn't match its months. To refresh by hand, run `scripts/fetch.py` and then `scripts/build.py` (Python 3, standard library only).
