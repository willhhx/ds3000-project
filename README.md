# DS3000 Group Project: Economic Health Across Countries

## Topic
This project analyzes inequality across countries by looking at how a country's economic health (GDP per capita) relates to other factors: population, life expectancy and school enrollment. The topic comes from Gillian's Phase 1 proposal.

## Key questions
1. Is there a correlation between a country's economic health and its percentage of school enrollment?
2. Does a country's population correlate with higher or lower economic health?
3. Broader question: which field has the highest correlation with economic health, and so where might attention and resources help the most?

## Data
World Bank API (worldbank.org), 2023 data, one call per indicator:
- GDP per capita (NY.GDP.PCAP.CD)
- Life expectancy (SP.DYN.LE00.IN)
- Total population (SP.POP.TOTL)
- Secondary school enrollment (SE.SEC.ENRR)

The indicators are merged into one country-level table (regions and income groups removed), cleaned and saved as a CSV.

## Approach
Scatterplots and top/bottom 10 country comparisons, plus a line of best fit (NumPy) with functions to check how well it fits.

## Responsibilities
1. Motivation, questions and pipeline summary: Gillian
2. Get, clean and merge the data: Will
3. Visualizations: Gillian
4. Model fit functions: Will
5. Ethics: Kidus
