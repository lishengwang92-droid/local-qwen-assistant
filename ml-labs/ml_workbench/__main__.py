import json
from . import classification, group_shift, pv_load
def main():
    print('1. Classification (synthetic)')
    print(json.dumps(classification.run()[0],indent=2,ensure_ascii=False))
    print('2. Cross-station regression (synthetic)')
    print(group_shift.run()[0].to_string(index=False))
    print('3. Monthly load and PV billing (synthetic)')
    print(pv_load.run()[0].to_string(index=False))
if __name__=='__main__':main()
