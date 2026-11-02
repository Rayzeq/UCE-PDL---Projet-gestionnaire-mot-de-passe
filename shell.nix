{ pkgs ? import <nixpkgs> { } }:
pkgs.mkShell {
  packages = with pkgs; [
    (python3.withPackages (ppkgs: with ppkgs; [
      pyside6
    ]))
    gammaray
  ];
}
