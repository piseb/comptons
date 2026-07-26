{
  description = "prometheia — dev shells (monorepo)";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-26.05";

  outputs = { self, nixpkgs }:
    let
      system = "x86_64-linux";
      pkgs = nixpkgs.legacyPackages.${system};
    in {
      devShells.${system} = {
        backend = pkgs.mkShell {
          packages = [ pkgs.python313 pkgs.uv pkgs.ruff ];
        };
        frontend = pkgs.mkShell {
          packages = [ pkgs.nodejs ];
        };
        default = pkgs.mkShell {
          inputsFrom = [
            self.devShells.${system}.backend
            self.devShells.${system}.frontend
          ];
        };
      };
    };
}
