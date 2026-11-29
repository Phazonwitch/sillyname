import sys

def doAwawa(numOfWas):
    result = "a"
    for i in range(numOfWas):
        result += "wa"
    return result

def main():
    numOfWas = int(sys.argv[1])
    awas = doAwawa(numOfWas)
    print(awas)


if __name__ == "__main__":
    main()