import random
import pandas as pd
n=int(input("enter the size"))
max_number=n*n
turn=0
winner=-1
def roll_dice():
    number=random.randint(1,6)
    return number
final_positions={}
player_0_dice_number_history=[]
player_1_dice_number_history=[]
player_2_dice_number_history=[]
player_3_dice_number_history=[]

player_0_dice_position_history=[]
player_1_dice_position_history=[]
player_2_dice_position_history=[]
player_3_dice_position_history=[]
while True:
    current_player=turn%4
    dice_number=roll_dice()
    
    if current_player==0:
        if current_player not in final_positions:
            final_positions[current_player]=dice_number
            player_0_dice_number_history.append(dice_number)
            player_0_dice_position_history.append(dice_number)
            turn+=1
        else:
            current_position=final_positions[current_player]
            temp_position=current_position+dice_number
            if temp_position>max_number:
                player_0_dice_number_history.append(dice_number)
                player_0_dice_position_history.append(current_position)
                turn+=1
            elif temp_position==max_number:
                player_0_dice_number_history.append(dice_number)
                player_0_dice_position_history.append(temp_position)
                final_positions[current_player]=temp_position
                winner=current_player
                turn+=1
                break
            else:
                next_position=temp_position
                player_0_dice_number_history.append(dice_number)
                player_0_dice_position_history.append(next_position)
                final_positions[current_player]=next_position
                turn+=1
                
    if current_player==1:
        if current_player not in final_positions:
            final_positions[current_player]=dice_number
            player_1_dice_number_history.append(dice_number)
            player_1_dice_position_history.append(dice_number)
            turn+=1
        else:
            current_position=final_positions[current_player]
            temp_position=current_position+dice_number
            if temp_position>max_number:
                player_1_dice_number_history.append(dice_number)
                player_1_dice_position_history.append(current_position)
                turn+=1
            elif temp_position==max_number:
                player_1_dice_number_history.append(dice_number)
                player_1_dice_position_history.append(temp_position)
                final_positions[current_player]=temp_position
                winner=current_player
                turn+=1
                break
            else:
                next_position=temp_position
                player_1_dice_number_history.append(dice_number)
                player_1_dice_position_history.append(next_position)
                final_positions[current_player]=next_position
                turn+=1
        
        
    if current_player==2:
        if current_player not in final_positions:
            final_positions[current_player]=dice_number
            player_2_dice_number_history.append(dice_number)
            player_2_dice_position_history.append(dice_number)
            turn+=1
        else:
            current_position=final_positions[current_player]
            temp_position=current_position+dice_number
            if temp_position>max_number:
                player_2_dice_number_history.append(dice_number)
                player_2_dice_position_history.append(current_position)
                turn+=1
            elif temp_position==max_number:
                player_2_dice_number_history.append(dice_number)
                player_2_dice_position_history.append(temp_position)
                final_positions[current_player]=temp_position
                winner=current_player
                turn+=1
                break
            else:
                next_position=temp_position
                player_2_dice_number_history.append(dice_number)
                player_2_dice_position_history.append(next_position)
                final_positions[current_player]=next_position
                turn+=1
        
    if current_player==3:
        if current_player not in final_positions:
            final_positions[current_player]=dice_number
            player_3_dice_number_history.append(dice_number)
            player_3_dice_position_history.append(dice_number)
            turn+=1
        else:
            current_position=final_positions[current_player]
            temp_position=current_position+dice_number
            if temp_position>max_number:
                player_3_dice_number_history.append(dice_number)
                player_3_dice_position_history.append(current_position)
                turn+=1
            elif temp_position==max_number:
                player_3_dice_number_history.append(dice_number)
                player_3_dice_position_history.append(temp_position)
                final_positions[current_player]=temp_position
                winner=current_player
                turn+=1
                break
            else:
                next_position=temp_position
                player_3_dice_number_history.append(dice_number)
                player_3_dice_position_history.append(next_position)
                final_positions[current_player]=next_position
                turn+=1
        
# print(player_0_dice_position_history)
# print(player_1_dice_position_history)
# print(player_2_dice_position_history)
# print(player_3_dice_position_history)
# print(final_positions)
# print(winner)
# print(player_0_dice_number_history)
# print(player_1_dice_number_history)
# print(player_2_dice_number_history)
# print(player_3_dice_number_history)
dice_history=[]
dice_history.append(player_0_dice_number_history)
dice_history.append(player_1_dice_number_history)
dice_history.append(player_2_dice_number_history)
dice_history.append(player_3_dice_number_history)
position_history=[]
position_history.append(player_0_dice_position_history)
position_history.append(player_1_dice_position_history)
position_history.append(player_2_dice_position_history)
position_history.append(player_3_dice_position_history)

win_status=[0,0,0,0]
win_status[winner]=1

players_name=["player 1","player 2","player 3","player 4"]
df=pd.DataFrame({"player number":players_name,"dice roll history":dice_history,"position history":position_history,"win status":win_status})
pd.set_option('display.max_columns', None)
pd.set_option('display.max_colwidth', None)

print(df)
        
        
    
