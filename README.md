# Battle of the Bands - Vote Ranker

Ranks bands from audience votes using 7 different algorithms.

## Setup

Edit constants.py and config file to configure bands, absent bands, and file paths.

## Usage

**Collect votes:**
```
python input.py
```
Enter rankings as a string of unique digits (e.g. `1356724`). Use `-` for abstentions.

**Run rankings:**
```
python rank.py
```

## Ranking Algorithms

| Algorithm | Method |
|---|---|
| Average Rank | Sort by mean rank |
| Eliminate Least Popular | Iteratively remove band with fewest 1st-place votes |
| Select Most Popular | Iteratively pick band with most 1st-place votes |
| Eliminate Most Unpopular | Iteratively remove band with most last-place votes |
| Select Least Unpopular | Iteratively pick band with fewest last-place votes |
| Eliminate Lowest Avg | Iteratively remove band with worst average rank |
| Select Highest Avg | Iteratively pick band with best average rank |


## Sample Output
```
Loaded 86 votes

Loaded 7 bands

=== Average Rank ===
Rank   Band                 Avg Rank
------------------------------------
1      Ongar Road               2.97
2      Phunky Monkeys           2.99
3      Warriors of Christ       3.27
4      Fearful Flyers           3.63
5      PEASOC                   4.06
6      OSTINATO                 4.85
7      Power Plant              6.24

=== Eliminate Least Popular ===
Rank   Band              
-------------------------
1      Ongar Road        
2      Phunky Monkeys    
3      PEASOC            
4      Warriors of Christ
5      Fearful Flyers    
6      OSTINATO          
7      Power Plant       

=== Select Most Popular ===
Rank   Band              
-------------------------
1      Ongar Road        
2      Phunky Monkeys    
3      Warriors of Christ
4      Fearful Flyers    
5      PEASOC            
6      OSTINATO          
7      Power Plant       

=== Eliminate Most Unpopular ===
Rank   Band              
-------------------------
1      Ongar Road        
2      Phunky Monkeys    
3      Warriors of Christ
4      Fearful Flyers    
5      PEASOC            
6      OSTINATO          
7      Power Plant       

=== Select Least Unpopular ===
Rank   Band              
-------------------------
1      Phunky Monkeys    
2      Ongar Road        
3      PEASOC            
4      Warriors of Christ
5      Fearful Flyers    
6      OSTINATO          
7      Power Plant       

=== Eliminate Lowest Avg ===
Rank   Band              
-------------------------
1      Ongar Road        
2      Phunky Monkeys    
3      Warriors of Christ
4      Fearful Flyers    
5      PEASOC            
6      OSTINATO          
7      Power Plant       

=== Select Highest Avg ===
Rank   Band              
-------------------------
1      Ongar Road        
2      Phunky Monkeys    
3      Warriors of Christ
4      Fearful Flyers    
5      PEASOC            
6      OSTINATO          
7      Power Plant
```

## Sample Output With Filter
```
Loaded 86 votes
Filtered 24 votes, 62 remaining

Loaded 7 bands

=== Average Rank ===
Rank   Band                 Avg Rank
------------------------------------
1      Ongar Road               2.85
2      Phunky Monkeys           3.05
3      Warriors of Christ       3.08
4      Fearful Flyers           3.50
5      PEASOC                   3.90
6      OSTINATO                 4.61
7      Power Plant              7.00

=== Eliminate Least Popular ===
Rank   Band              
-------------------------
1      Ongar Road        
2      Warriors of Christ
3      PEASOC            
4      Phunky Monkeys    
5      Fearful Flyers    
6      Power Plant       
7      OSTINATO          

=== Select Most Popular ===
Rank   Band              
-------------------------
1      Ongar Road        
2      Phunky Monkeys    
3      Warriors of Christ
4      Fearful Flyers    
5      PEASOC            
6      OSTINATO          
7      Power Plant       

=== Eliminate Most Unpopular ===
Rank   Band              
-------------------------
1      Ongar Road        
2      Phunky Monkeys    
3      Warriors of Christ
4      Fearful Flyers    
5      PEASOC            
6      OSTINATO          
7      Power Plant       

=== Select Least Unpopular ===
Rank   Band              
-------------------------
1      PEASOC            
2      Warriors of Christ
3      Fearful Flyers    
4      Ongar Road        
5      OSTINATO          
6      Phunky Monkeys    
7      Power Plant       

=== Eliminate Lowest Avg ===
Rank   Band              
-------------------------
1      Ongar Road        
2      Phunky Monkeys    
3      Warriors of Christ
4      Fearful Flyers    
5      PEASOC            
6      OSTINATO          
7      Power Plant       

=== Select Highest Avg ===
Rank   Band              
-------------------------
1      Ongar Road        
2      Phunky Monkeys    
3      Warriors of Christ
4      Fearful Flyers    
5      PEASOC            
6      OSTINATO          
7      Power Plant
```