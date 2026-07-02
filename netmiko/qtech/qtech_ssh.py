from netmiko.cisco_base_connection import CiscoSSHConnection


class QtechSSH(CiscoSSHConnection):
    def config_mode(
        self,
        config_command: str = "config terminal",
        pattern: str = "",
        re_flags: int = 0,
    ) -> str:
        return super().config_mode(
            config_command=config_command, pattern=pattern, re_flags=re_flags
        )
