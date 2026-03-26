import os
import re

def get_user_auth_times(user_id):
    times = []
    log_dir = "log"

    for file in os.listdir(log_dir):
        if file.startswith("auth.log"):
            with open(os.path.join(log_dir, file), "r") as f:
                for line in f:
                    # more flexible match
                    if "Accepted" in line and user_id in line:
                        parts = line.split()
                        times.append(" ".join(parts[0:3]))

    return times
def get_invalid_logins():
    invalid_counts = {}
    seen_events = set()   # 🔥 prevents duplicates
    log_dir = "log"

    for file in os.listdir(log_dir):
        if file.startswith("auth.log"):
            with open(os.path.join(log_dir, file), "r") as f:
                for line in f:
                    if "Invalid user" in line:
                        if line in seen_events:
                            continue
                        seen_events.add(line)

                        parts = line.split()
                        user = parts[parts.index("user") + 1]
                        invalid_counts[user] = invalid_counts.get(user, 0) + 1

    return invalid_counts

def extract_log_files(filename):
    log_dir = "log"
    output_file = os.path.join(log_dir, f"{filename}.all")

    with open(output_file, "w") as outfile:
        for file in sorted(os.listdir(log_dir)):
            if file.startswith(filename + ".") and file != f"{filename}.all":
                with open(os.path.join(log_dir, file), "r") as infile:
                    outfile.write(infile.read())


def compare_invalid_IPs():
    invalid_ips = set()
    blocked_ips = set()
    log_dir = "log"

    # 🔹 Extract IPs from auth logs
    for file in os.listdir(log_dir):
        if file.startswith("auth.log"):
            with open(os.path.join(log_dir, file), "r") as f:
                for line in f:
                    if "Invalid user" in line:
                        parts = line.split()
                        ip = parts[-1]   # IP is LAST item
                        invalid_ips.add(ip)

    # 🔹 Extract IPs from firewall logs
    for file in os.listdir(log_dir):
        if file.startswith("ufw.log"):
            with open(os.path.join(log_dir, file), "r") as f:
                for line in f:
                    match = re.search(r"SRC=(\d+\.\d+\.\d+\.\d+)", line)
                    if match:
                        blocked_ips.add(match.group(1))

    return invalid_ips & blocked_ips
