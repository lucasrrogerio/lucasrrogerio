import argparse
import os
import re
import sys

def validate_name(name):
    """
    Validates the skill name according to the spec:
    - 1-64 chars
    - lowercase letters, numbers, and hyphens only
    - cannot start or end with a hyphen
    - cannot contain consecutive hyphens
    """
    if not (1 <= len(name) <= 64):
        return False, "Name must be 1-64 characters."
    
    if not re.match(r"^[a-z0-9]([a-z0-9-]*[a-z0-9])?$", name):
        return False, "Name must contain only lowercase letters, numbers, and hyphens, and cannot start/end with a hyphen."
    
    if "--" in name:
        return False, "Name cannot contain consecutive hyphens."
        
    return True, ""

def validate_description(description):
    """
    Validates description:
    - 1-1024 chars
    - Must start with 'Use when...'
    """
    if not (1 <= len(description) <= 1024):
        return False, "Description must be 1-1024 characters."
    
    if not description.startswith("Use when"):
        return False, "Description must start with 'Use when...' and ONLY describe triggering conditions (never summarize the workflow)."
        
    return True, ""

def generate_frontmatter(args):
    frontmatter = ["---"]
    frontmatter.append(f"name: {args.name}")
    frontmatter.append(f"description: {args.description}")
    
    if args.license:
        frontmatter.append(f"license: {args.license}")
        
    if args.compatibility:
        if len(args.compatibility) > 500:
            print("Warning: compatibility field exceeds 500 characters.", file=sys.stderr)
        frontmatter.append(f"compatibility: {args.compatibility}")
        
    frontmatter.append("---")
    return "\n".join(frontmatter)

def main():
    parser = argparse.ArgumentParser(description="Scaffold a new skill following the Agent Skills specification.")
    parser.add_argument("--name", required=True, help="Name of the skill")
    parser.add_argument("--description", required=True, help="Description of the skill")
    parser.add_argument("--license", help="Optional license field")
    parser.add_argument("--compatibility", help="Optional compatibility field")
    
    args = parser.parse_args()
    
    is_valid, error_msg = validate_name(args.name)
    if not is_valid:
        print(f"Error: {error_msg}", file=sys.stderr)
        sys.exit(1)
        
    is_valid, error_msg = validate_description(args.description)
    if not is_valid:
        print(f"Error: {error_msg}", file=sys.stderr)
        sys.exit(1)

    # Assuming we run this from the skill directory or workspace root
    # We will resolve the path based on a 'skills' directory logic
    # Find the nearest 'skills' directory, or create one in CWD if none exists.
    # We will just assume we create 'skills/name' relative to CWD.
    
    base_dir = os.path.join(os.getcwd(), "skills", args.name)
    
    if os.path.exists(base_dir):
        print(f"Error: Skill directory '{base_dir}' already exists.", file=sys.stderr)
        sys.exit(1)
        
    try:
        # Create directories
        os.makedirs(os.path.join(base_dir, "scripts"), exist_ok=True)
        os.makedirs(os.path.join(base_dir, "references"), exist_ok=True)
        os.makedirs(os.path.join(base_dir, "assets"), exist_ok=True)
        
        # Create SKILL.md
        skill_file_path = os.path.join(base_dir, "SKILL.md")
        with open(skill_file_path, "w") as f:
            f.write(generate_frontmatter(args) + "\n\n")
            
        print(f"Successfully scaffolded skill '{args.name}' at {base_dir}")
        print("Please populate SKILL.md with the gathered context.")
        
    except Exception as e:
        print(f"Failed to scaffold skill: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
