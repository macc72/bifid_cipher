word_to_encrypt = ''

############################## - making the grid - ##############################
def p_grid():
    rows = 5
    cols = 5

    coordinates = []

    for i in range(rows):
        for j in range(cols):
            coordinates.append((i+1, j+1))

    return coordinates

   
############################## - filling the grid - ##############################
def  grid_letters(sec_kword= None):

    def_letters = [chr(i) for i in range(65, 91) if i != 74]

    if not sec_kword:
        sec_kword = def_letters
    else:
        sec_kword = sec_kword.upper().replace(' ', '')


    letters = []

    for letter in sec_kword:
        if letter not in letters:          
            letters.append(letter)

            
    for letter in def_letters:
        if letter not in letters:
            letters.append(letter) 
            
    return letters

############################## - mapping each letter to their grid coordinate - ##############################
def coordinate_generator(word= False):

    coordinates = p_grid()
    letters = grid_letters()

    my_dict = dict(zip(letters, coordinates))
    
print(grid_letters('juice'))
print(len(grid_letters('juice')))




