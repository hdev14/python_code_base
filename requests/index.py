from GithubGateway import GithubGateway

def main():
  github_gateway = GithubGateway()

  user = github_gateway.get_user_by_username("hdev14")
  
  if user is not None:
    print(f'Name: {user["name"]}\nUsername: {user["login"]}\nRepositories: {user["public_repos"]}\nCreated at: {user["created_at"]}')
    return
  
  print("User not found")


if __name__ == "__main__":
  main()




