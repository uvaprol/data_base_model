import db_model


commands = {
    'h': db_model.h
}

while True:
    c = input(':\t')
    c = c.replace('  ', ' ')
    c = c.replace('  ', ' ')
    try:
        c, a = c.split(' ')
        print(commands[c](a))
    except:
        print(commands[c]())

