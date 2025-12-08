# One Day @Peak Data Science Workshop

## Introduction

Welcome to the **One Day @Peak** _Data Science_ workshop! This workshop is designed to introduce participants to the basics of data analysis and data science using SQL and Python. Participants will learn how to analyze data, create visualizations and simulate in-game events.

## Prerequisites

- Basic knowledge of Python
- Basic knowledge of SQL

## Data Description

The dataset that will be used in this workshop can be downloaded from this [link](https://drive.google.com/file/d/1d7KLOrj-JpZgfyKJzGxtUQQ0ZbHdLIVA/view?usp=sharing).
The dataset has been artificially generated and contains data for an imaginary mobile casual game. The data is divided into 5 different tables, each representing different aspects of the game.

- install
- advertising cost
- purchase
- level end
- exchange rates

### Install Events

Install events are generated when a user installs the game.

When a user installs the game, an install event is generated. Install events have the following fields:

| Field        | Description                                              |
| ------------ | -------------------------------------------------------- |
| user_id      | Unique identifier for the user                           |
| install_time | Timestamp when the app was installed by the user         |
| ad_network   | Name of the ad network that was used to acquire the user |
| country      | Country code of the user                                 |

If the ad_network is `Organic`, it means that the user installed the app without any advertising campaign. There is no cost for Organic user acquisition.

Sample data for install events:

| install_time        | user_id | country | ad_network |
| ------------------- | ------- | ------- | ---------- |
| 2025-01-01 20:07:01 | 1000    | US      | Applovin   |
| 2025-01-01 17:05:37 | 1001    | US      | Google     |
| 2025-01-01 00:35:12 | 1002    | GB      | Organic    |
| 2025-01-01 08:51:55 | 1003    | DE      | Facebook   |
| 2025-01-01 04:13:48 | 1004    | US      | Google     |

### Advertising Costs

Scaling up a mobile game is a challenging task. It is nearly impossible to scale effectively with only organic installs. Marketing team spends money on advertising campaigns to acquire users. The cost of acquiring users through advertising campaigns is recorded in the advertising cost data.

The advertising cost data has the following fields:

| Field      | Description                                              |
| ---------- | -------------------------------------------------------- |
| date       | Timestamp when the app was installed by the user         |
| ad_network | Name of the ad network that was used to acquire the user |
| country    | Country code of the user                                 |
| cost       | Sum of the cost for date, ad_network and country in USD. |

Sample data for advertising costs:

| date                | ad_network | country | cost    |
| ------------------- | ---------- | ------- | ------- |
| 2025-01-01 01:05:40 | Google     | US      | 112.107 |
| 2025-01-01 01:05:40 | Google     | JP      | 100.896 |
| 2025-01-01 16:05:41 | Applovin   | US      | 102.548 |
| 2025-01-10 05:38:55 | Facebook   | TR      | 25.765  |
| 2025-01-10 09:14:26 | Google     | US      | 193.235 |

### Purchase Data

When a successful in-app purchase is made, a purchase event is generated. The purchase data has the following fields:

| Field          | Description                                                    |
| -------------- | -------------------------------------------------------------- |
| purchase_time  | Timestamp when the purchase was made                           |
| user_id        | Unique identifier for the user                                 |
| transaction_id | Unique ID of the transaction                                   |
| currency       | Currency of the purchase                                       |
| price          | Price of the product                                           |
| reason         | Reason for the purchase, can be one of `ego`, `store`, `offer` |

Sample data for purchase events:

| purchase_time       | user_id | transaction_id                       | currency | price   | reason |
| ------------------- | ------- | ------------------------------------ | -------- | ------- | ------ |
| 2025-01-01 12:46:59 | 1049    | dfe1df1c-05d2-4f1c-9563-1b3a4ce6ba82 | USD      | 1       | ego    |
| 2025-01-01 12:35:11 | 1223    | 93fb5e84-5aeb-4416-a391-c2b509918397 | JPY      | 785.953 | ego    |
| 2025-01-01 03:04:46 | 1363    | e54ef6b1-ddb0-4482-b715-63ca73c1f634 | JPY      | 785.953 | store  |
| 2025-01-01 06:19:12 | 1372    | 5994a776-410f-4178-a096-f80e36b4e5bf | EUR      | 4.829   | ego    |
| 2025-01-01 05:36:43 | 1537    | bf40430b-71a2-4986-bd1a-3ce4060ebab0 | EUR      | 0.966   | ego    |

### Level End Data

After a successful level completion or failure, a level end event is generated. LevelEnd event has the following fields:

| Field     | Description                                      |
| --------- | ------------------------------------------------ |
| user_id   | Unique identifier for the user                   |
| timestamp | Timestamp when the level was completed or failed |
| level     | Level number                                     |
| result    | Result of the level attempt                      |

Notes:

- `timestamp` format is `YYYY-MM-DD HH:MM:SS`
- `result` is an integer value that represents the result of the level:
  - result = 1 -> win
  - result = 0 -> lose
- A user cannot play the level after successful completion.

Sample data for level end events:

| timestamp           | user_id | level | result |
| ------------------- | ------- | ----- | ------ |
| 2025-01-01 20:09:45 | 1000    | 1     | 1      |
| 2025-01-01 20:11:09 | 1000    | 2     | 0      |
| 2025-01-01 20:12:13 | 1000    | 2     | 1      |
| 2025-01-01 20:13:43 | 1000    | 3     | 0      |
| 2025-01-01 20:14:48 | 1000    | 3     | 0      |
| 2025-01-01 20:16:06 | 1000    | 3     | 0      |

### Exchange Rates

The exchange rates data is used to convert the purchase amount to USD. The exchange rates data has the following fields:

| Field           | Description                                 |
| --------------- | ------------------------------------------- |
| date            | Date of the exchange rate                   |
| currency        | Currency code that will be converted to USD |
| conversion_rate | Conversion rate                             |

For example, if the conversion rate for `TRY` on `2025-03-14` is `36.6`, it means that `1 USD` is equal to `36.6 TRY`. The conversion rate for the date when the purchase was made should be used to convert the purchase amount to USD. Here is an example that shows how a row in the exchange rates data would look like this:

| date       | currency | conversion_rate |
| ---------- | -------- | --------------- |
| 2025-03-14 | TRY      | 36.6            |
| 2025-03-14 | EUR      | 1.2             |
| 2025-03-14 | JPY      | 150.6           |

## Tasks

### TASK 1: Retention analysis

This task involves analyzing how well the game retains players over time.
Using `install` and `level end` data, you'll track when players first appear in the game and for how long they continue to play.

- Calculate retention rates for different time intervals (1, 3, 7, and 30 days) for each ad network, ensuring the retention rate is computed separately for each install date.
- Visualize the retention rates over time.
- Visualize the DAU (Daily Active Users) over time.

### TASK 2: ROI analysis

ROI analysis involves calculating the return on investment for the advertising campaigns.
Using the `purchase`, `install` and `advertising cost` data, you'll calculate the ROI for each ad network. For simplicity we will assume that each ad network has a single campaign.

ROI is calculated as follows:

```plaintext
ROI = Revenue / Cost
```

Note: In literature this is called as ROAS (Return on Advertising Spend) but for the sake of simplicity we will call it ROI.

- Group players by install cohort and `ad network`. An install cohort is a group of players who installed the game on the same day.
- Visualize revenues and costs generated by each ad network over time.
- Visualize the ROI over time for each ad network.
- Identify which ad network provide the best ROI and which may be underperforming.

### TASK 3: Level Analysis

This task focuses on the player behaviors in game levels and understanding level characteristics that affect game performance.

- Calculate the average number of tries to complete a level.
- Create visualizations to show level difficulty patterns.
- Inform product team about the anomalies in average level try numbers.

### TASK 4: Match-making

#### Star Tournament Event Mechanics

- Star Tournament is a competitive event where exactly 50 players compete in each match.
- Matchmaking occurs sequentially: when a player requests to join, they're added to the current open match until it reaches 50 players, at which point the match begins
- After a match starts, new join requests initiate a new match that follows the same filling process
- Players can join only one match per day
- Each day at 00:00 a new Star Tournament event begins and at 23:59 the event ends automatically.
- Players earn stars by winning levels within the match. Each level win grants 1 star.
- The three players who accumulate the most stars by the end of a match are declared winners.

#### Evaluate the current matchmaking system

- Simulate the current system using the `level end` data. Evaluate the advantages and disadvantages of the sequential filling approach.
- Analyze how the first-come-first-served matching impacts player experience and competition balance.

### TASK 5: User Skill Segmentation (Bonus 👀)

This task involves analyzing and categorizing players based on their skill levels. A skill level is a measure of how well a player performs in the game. `Master`, `Beginner`, `Moderate` are some examples of skill levels.

- Use the `level end` data to analyze player performance. Create a metric that quantifies players' skills based on their level completion rates, win/loss ratios, and segment players into different skill levels based on this skill-based metric. For example `Master` players are those who have a high win rate and complete levels quickly, while `Beginner` players may struggle to win levels and take longer to complete them.
- Implement a skill-based matchmaking system that groups players of similar skill levels together. Which means Master players will be matched with other Master players, and Beginner players will be matched with other Beginner players.
- Evaluate the advantages and disadvantages of this approach compared to first-come-first-served matching.
