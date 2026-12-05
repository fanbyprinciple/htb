You are a security engineer tasked with scanning and remediating key vulnerabilities in Forela's Active Directory domain using Semperis Purple Knight.

To solve this Sherlock follow the below steps:

    Spawn the VM and wait for everything to fully startup (approx 3 mins)
    Connect to the IP address using RDP and the credentials provided
    From the Desktop, right-click and run Purple Knight as Administrator. When prompted enter the password H4ck_The_Blue_!
    Perform a full scan of the forela.local Active Directory Forest (approx 2 mins)
    When you remediate the finding listed in a task, the corresponding flag will appear on the desktop. This can sometimes take up to a minute to show.
    When complete you can optionally rescan the environment to see the improvement in score. Remember to relaunch PurpleKnight as Administrator to ensure you have full access.

NB. While the objective of the Sherlock is to get as clean a Purple Knight report as possible, as objects in the Active Directory age, it is possible that new findings that are not listed in the tasks will appear in the report. You can also attempt to remediate these and rescan the environment should you wish.