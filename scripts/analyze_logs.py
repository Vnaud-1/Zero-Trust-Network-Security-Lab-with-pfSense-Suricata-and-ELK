import os

LOG_DIR = '../data/sample_logs/'

def analyze_logs():
    print(f'Analyzing logs in {LOG_DIR}...')
    # Thêm logic phân tích alerts, count blocked connections, etc.
    for f in os.listdir(LOG_DIR):
        print(f'Found log: {f}')

if __name__ == '__main__':
    analyze_logs()
