#import "../../text_brain.py" as text_brain # if your python can not do this, your are using a shit version. maybe public version
def my_import_function(file_path, replace_dict={}):
    with open(file_path, "r") as f:
        code = f.read()
    for key, value in replace_dict.items():
        code = code.replace(key, value)
    code = code.split('if __name__ == "__main__":')[0]
    #print(code)
    exec(code, globals())

file_path = "../../text_brain.py"
my_import_function(file_path, {
    ' = "./yingshaoxo_language.txt"': ' = "./coding_knowledge.txt"',
})

from auto_everything.terminal import Terminal
terminal = Terminal()

def string_strip(a_string):
    return a_string.strip()

def run_command(a_string):
    return terminal.run_command(a_string)

def speak(a_string):
    result = run_command('speak ' + '"' + a_string + '"')

old_code = """
jiaobaba
jiaomama
jiaojisheng yeye
nizhenbang, nitingdaolesha?
"""
test_code = """
nizhenbang, nitingdaolesha?
"""
run(test_code)

#write a hello world software.
#main()
