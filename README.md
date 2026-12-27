In 1961 Nigeria made almost half of the world's palm oil: 45%. It now makes under 2%, though its own output has more than doubled. Indonesia makes 59% and Malaysia 23%. This dataset, from the UN's Food and Agriculture Organization (FAO), gives palm oil production, the fruit harvest and the area harvested for 45 countries since 1961.

Updated annually (see Upkeep). The newest palm oil figures are for 2023. Fruit and area run to 2024.

## What stands out

- **The world makes more than 50 times as much palm oil as in 1961.** Output went from 1.5 million tonnes to 80 million in 2023. It has hardly grown since 2019, when it was 79 million.
- **The lead moved from Africa to Asia.** Malaysia passed Nigeria in 1971 and made more than half of the world's palm oil throughout the 1980s. Indonesia has led every year since 2009. The two now make more than four-fifths of it.
- **The land harvested has grown eightfold.** Oil palms were harvested on 3.6 million hectares in 1961 and 29 million in 2023, almost the size of Italy. The average hectare now gives 2.7 tonnes of oil, against 0.4 tonnes in 1961.
- **Nigeria still has a vast area of oil palm.** FAO puts it at 4.5 million hectares, about a third of Indonesia's, for about 3% as much oil. A [2023 study for the Roundtable on Sustainable Palm Oil](https://rspo.org/wp-content/uploads/RSPO-IMO-Baseline-Study-Report.pdf) says wild or semi-wild groves supply about 80% of the fruit processed there.

## Data

- `data/summary.csv`: one row per country, with the newest figures, share of the world, change over ten years and peak year. Start here.
- `data/countries.csv`: one row per country and year, with palm oil, fruit, area and oil per hectare.
- `data/regions.csv`: the same for the world, continents and country groups.

## Caveats

- **Nigeria's recent figures are rough.** Its oil figures since 2019 are unofficial. The last official figure for the area is from 1995. FAO has estimated it every year since, perhaps too high: the study above, which covers one state but quotes older national figures, says smallholders have 3 million hectares at most.
- **Oil per hectare is a rough guide.** Many areas are estimates or unofficial, Indonesia's included (see the status columns). Honduras's oil looks too high for its fruit: 33% of the weight, against 13% to 24% in other large producers.
- **Indonesia's output jumps by 46% in 2006.** That looks like a change in counting, though we found no note about it.
- **Area harvested is not area planted.** It leaves out young trees, and doesn't show how the land was used before. For forest loss, see [tree cover loss by country](https://datahub.io/core/tree-cover-loss).
- **Palm kernel oil is not included.** It is pressed from the seed, not the flesh of the fruit.

## Source and licence

Source: FAO. 2025. [FAOSTAT: Crops and livestock products](https://www.fao.org/faostat/en/#data/QCL). Accessed on 23 December 2026. Licence: CC-BY-4.0. FAO's file covers every crop; the oil palm rows, as downloaded, are in [`archive/`](https://github.com/datasets/palm-oil-production/tree/main/archive).

Licence: CC BY 4.0. FAO's [database terms](https://www.fao.org/contact-us/terms/db-terms-of-use/en/) say: "Unless specified otherwise in their metadata or webpage, all datasets disseminated through FAO corporate statistical databases (see examples in Annex 1) are licensed under the Creative Commons Attribution-4.0 International licence (CC BY 4.0)". That is "as complemented by" further terms, which ask for the credit above, rule out suggesting FAO's endorsement and add: "Datasets shall not be used for or in conjunction with the promotion of a commercial enterprise and/or its product(s) or services (s)". DataHub worked out the shares and the oil per hectare; FAO does not endorse this copy.

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/palm-oil-production/blob/main/.github/workflows/update.yml) checks FAO's file every month. FAO last updated it on 31 December 2025. The build stops if columns, units or the list of areas change, history shrinks, or the countries don't add up to FAO's world total. To refresh by hand, run `scripts/fetch.py` and then `scripts/build.py` (Python 3, standard library only).
