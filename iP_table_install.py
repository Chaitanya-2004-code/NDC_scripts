import subprocess as sp

def run_task(cmd):
    for i in cmd:
        print("\n","="*8,i,"="*8)
        sp.getoutput(i)


print("Replacing Firewall to iptables")    
cmds=["sudo systemctl disable --now firewalld",
        "sudo systemctl mask firewalld",
        "sudo yum install -y iptables-services iptables-utils",
        "sudo systemctl start iptables",
        "sudo systemctl enable iptables"]
run_task(cmds)

file_path="/etc/sysctl.conf"

with open(file_path,"r") as f:
    data=f.read()

if "net.ipv4.ip_forward = 1" in data:
    print("Forwarding is already configured in /etc/sysctl.conf \n")
else:
    sp.getoutput('echo "net.ipv4.ip_forward = 1" | sudo cat >> /etc/sysctl.conf ')
    sp.getoutput("sudo sysctl -p")
    a=sp.getoutput("cat /proc/sys/net/ipv4/ip_forward" )
    print(f"{a} \ndone IP Forwarding")
    
