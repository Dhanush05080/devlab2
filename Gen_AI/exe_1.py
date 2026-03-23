directions = ["North", "south", "east", "west", "west"]

def reduce_directions(dirs):
    changed = True
    while changed:
        changed = False
        i = 0
        while i < len(dirs) - 1:
            if (dirs[i] == "North" and dirs[i+1] == "south") or \
               (dirs[i] == "south" and dirs[i+1] == "North") or \
               (dirs[i] == "east" and dirs[i+1] == "west") or \
               (dirs[i] == "west" and dirs[i+1] == "east"):
                dirs.pop(i)
                dirs.pop(i)
            else:
                i += 1
    return dirs

result = reduce_directions(directions)
print("Final directions:", result)