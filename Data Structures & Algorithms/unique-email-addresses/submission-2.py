class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:
        seen = set()

        for email in emails:
            valid_email = []
            splitted = email.split("@")
            local_name = splitted[0]
            domain_name = splitted[1]
            i = 0

            while i < len(local_name):
                if local_name[i] == ".":
                    i += 1
                if local_name[i] == "+":
                    break
                valid_email.append(local_name[i])
                i += 1

          
            
            valid_email.append("@")
            valid_email.append(domain_name)
            email = "".join(valid_email)

            print(email)

            if email in seen:
                continue
            else:
                seen.add(email)

        return len(seen)
