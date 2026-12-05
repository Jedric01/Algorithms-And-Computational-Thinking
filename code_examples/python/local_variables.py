name = 'Alex'

def bar():
    name = 'Charlie'
    print(name)


def foo():
    name = 'Bob'
    print(name)
    bar()

    print

if __name__ == '__main__':
    # foo()
    # print("local_variables is being executed!")

    if 0:
        print("hello")