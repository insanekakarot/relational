import subprocess


def build_command(ip = True, ipv4 = True, ipv6 = True):
    _command = []
    _prefix = "dig"
    _command.append(_prefix)
    # print(_command)
    if ipv4 and not ipv6:
        _command.append("-4")
    elif ipv6 ad not kpv4 

        

def exec(cmd: list, max_retries: int = 3, timeout: int = 10):
    _succeed = False
    _attempt = 1
    while not _succeed:
        print("Attempt:", _attempt)
        if _attempt <= max_retries:
            try:
                result = subprocess.run(cmd, timeout, capture_output=True, text=True)
                _succeed = True
                _attempt += 1
                return result.stdout

            except Exception as e:
                raise e
                _attempt +=1

        else:
            raise(f"Not received, even after trying {max_retries} times")


# command = ["dig", "198.41.0.4", "seishiro.site"]
# result = exec(command)
# print(result)

build_command()
