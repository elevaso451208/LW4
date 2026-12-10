import pandas as pd

items = {
    "r": {"size": 3, "points": 25},
    "p": {"size": 2, "points": 15},
    "a": {"size": 2, "points": 15},
    "m": {"size": 2, "points": 20},
    "i": {"size": 1, "points": 5},
    "k": {"size": 1, "points": 15},
    "x": {"size": 3, "points": 20},
    "t": {"size": 1, "points": 25},
    "f": {"size": 1, "points": 15},
    #"d": {"size": 1, "points": 10}, 
    #Добавим в рюкзак в самом начале и не будем учитывать
    "s": {"size": 2, "points": 20},
    "c": {"size": 2, "points": 20}
}

START_POINTS = 15 + 10
for object in items:
    START_POINTS -= items[object]["points"]

def gen_table(items, max_cells):
    table = [[START_POINTS for _ in range(max_cells+1)] for _ in range(len(items))]
    for row, (object, item) in enumerate(items.items()):
        size = item["size"]
        points = item["points"]
        table[row][max_cells] = object
        for col, current_limit in enumerate(range(1, max_cells+1)):
            if row == 0:
                if size <= current_limit:
                    table[row][col] += 2 * points
                continue
            prev_points = table[row-1][col]
            if size > current_limit:
                table[row][col] = prev_points
            elif size == current_limit:
                table[row][col] = max(START_POINTS + 2 * points, prev_points)
            else:
                prev_rest = table[row-1][col-size]
                table[row][col] = max(prev_points, prev_rest + 2 * points)
    return table

def remove_dup(lst):
    uniq_lst = []
    for elem in lst:
        if elem not in uniq_lst:
            uniq_lst.append(elem)
    return uniq_lst

def gen_items_list(items, df_table):
    items_list = []
    len_col = len(df_table.columns)
    len_row = len(df_table)
    for start_row in range(len_row):
        for start_col in range(len_col):
            if df_table.iloc[start_row, start_col] <= 0: continue
            col = start_col
            current_list = [["d", 1]]
            for row in range(start_row, 0, -1):
                if df_table.iloc[row-1, col] == df_table.iloc[row, col]: continue
                elem = df_table.index[row]
                current_list.append([elem, items[elem]["size"]])
                col -= items[elem]["size"]
                if col < 0: break
            if col >= 0 and df_table.iloc[0, col] > START_POINTS:
                elem = df_table.index[0]
                current_list.append([elem, items[elem]["size"]])
            items_list.append(current_list)
    return remove_dup(items_list)

def creat_backpack(items_list, BACKPACK_LEN, BACKPACK_WID):
    backpack = [[" " for _ in range(BACKPACK_WID)] for _ in range(BACKPACK_LEN)]
    items_it = 0
    flag = 0
    for i in range(BACKPACK_LEN):
        for j in range(BACKPACK_WID):
            backpack[i][j] = items_list[items_it][0]
            items_list[items_it][1] -= 1
            if items_list[items_it][1] <= 0:
                items_it += 1
                if items_it >= len(items_list):
                    flag = 1
                    break
        if flag: break
    return backpack

def MAIN(task):
    BACKPACK_LEN = 3
    BACKPACK_WID = 3
    #Обязательный антидот
    BACKPACK_FREE_SIZE = BACKPACK_LEN * BACKPACK_WID - 1
    if task == "size=seven":
        BACKPACK_FREE_SIZE = 7 - 1 #Для инвентаря в 7 ячеек
    table = gen_table(items, BACKPACK_FREE_SIZE)
    df_table = pd.DataFrame(table)
    keys = list(items.keys()) 
    df_table.index = keys
    df_table.columns = list(range(1, len(table[0]) + 1))
    df_table = df_table.drop(columns=[df_table.columns[-1]])
    items_list = gen_items_list(items, df_table)
    if items_list == []:
        print("Решения не существует.")
        print(df_table)
        return
    for variant in items_list:
        backpack = creat_backpack(variant, BACKPACK_LEN, BACKPACK_WID)
        end_points = START_POINTS
        for elem in variant:
            if elem[0] == "d": continue
            end_points += 2 * items[elem[0]]["points"]
        for row in backpack:
            for col in row:
                print(f"[{col}] ", end=' ')
            print()
        print("Итоговые очки выживания:", end_points, end='\n\n')

print("ALL ANSWERS:")
MAIN("main_task")

print("\nFor seven-cells backpack:")
MAIN("size=seven")