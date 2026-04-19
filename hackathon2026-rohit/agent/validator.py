# starter file
def validate_action(action, results):
    if action == "issue_refund" and "check_refund_eligibility" not in results:
        return False
    return True