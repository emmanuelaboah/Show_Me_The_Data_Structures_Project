class Group(object):
    def __init__(self, _name):
        self.name = _name
        self.groups = []
        self.users = []

    def add_group(self, group):
        self.groups.append(group)

    def add_user(self, user):
        self.users.append(user)

    def get_groups(self):
        return self.groups

    def get_users(self):
        return self.users

    def get_name(self):
        return self.name


def is_user_in_group(user, group):
    """Search direct and inherited memberships, including cyclic group graphs."""
    pending = [group]
    visited = {group}
    while pending:
        current = pending.pop()
        if user in current.get_users():
            return True
        for child in current.get_groups():
            if child not in visited:
                visited.add(child)
                pending.append(child)
    return False


if __name__ == "__main__":
    root, first, second = Group("root"), Group("first"), Group("second")
    root.add_group(first)
    root.add_group(second)
    second.add_user("member")
    second.add_group(root)
    assert is_user_in_group("member", root)
    assert is_user_in_group("member", second)
    assert not is_user_in_group("first", root)
    assert not is_user_in_group("unknown", root)
    print("Group membership checks passed")
