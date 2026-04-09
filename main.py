import csv
import time
import uuid

def load_data(filename):
    data = []
    with open(filename, 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            data.append(row)
    return data

def process_alert(alert, workflows, incidents):
    print(f"Processing alert: {alert}")
    for workflow in workflows:
        if workflow['alert_type'] == alert['alert_type']:
            action = workflow['action']
            break
    else:
        print("No matching workflow found")
        return

    recent_incidents = [incident for incident in incidents if incident['service'] == alert['service'] and incident['status'] == 'Resolved' and time.time() - float(incident['timestamp']) < 300]
    if recent_incidents:
        print("Recent incident found, escalating to human")
        action = 'Escalate to Human'

    print(f"Taking action: {action}")
    return action

def execute_action(action, alert):
    print(f"Executing action: {action}")
    if action == 'Escalate to Human':
        print("Escalated to human")
    else:
        print("Action executed successfully")
    return 'Resolved' if action != 'Escalate to Human' else 'Escalated'

def log_incident(action, alert, status):
    with open('incidents.csv', 'a', newline='') as file:
        fieldnames = ['id', 'service', 'action', 'status']
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        if file.tell() == 0:
            writer.writeheader()
        writer.writerow({'id': str(uuid.uuid4()), 'service': alert['service'], 'action': action, 'status': status})

def main():
    alerts = load_data('alerts.csv')
    workflows = load_data('workflows.csv')
    incidents = load_data('incidents.csv')
    for alert in alerts:
        action = process_alert(alert, workflows, incidents)
        if action:
            status = execute_action(action, alert)
            log_incident(action, alert, status)

if __name__ == "__main__":
    main()
