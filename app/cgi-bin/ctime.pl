# ctime.pl - shim de compatibilite Linux
# L'original Web Tours (Windows/Perl ancien) fait "require 'ctime.pl'".
# Les Perls modernes ne le fournissent plus dans @INC : on fournit l'equivalent.
use POSIX qw(strftime);
sub ctime {
    my $t = shift;
    return strftime("%a %b %e %H:%M:%S %Y", localtime($t));
}
1;
