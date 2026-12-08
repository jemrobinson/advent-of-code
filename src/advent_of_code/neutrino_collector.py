from advent_of_code.data_loaders import load_file_as_lines


class NeutrinoCollector:
    def __init__(self, filename: str) -> None:
        for line in load_file_as_lines(filename):
            match line.split():
                case ["Seed:", seed]:
                    self.seed = seed
                case ["Password", "start:", start]:
                    self.pwd_start = int(start)
                case ["Password", "length:", length]:
                    self.pwd_len = int(length)

    def password(self) -> str:
        password = self.seed
        for idx in range(self.pwd_start):
            password += password[idx - 1 : 2 * idx - 1][::-1]
            if len(password) > self.pwd_start + self.pwd_len:
                return password[self.pwd_start - 1 : self.pwd_start + self.pwd_len - 1]
        return ""
