#  Copyright (c) 2026, Greg Michael
#  Licensed under BSD 3-Clause License. See LICENSE.txt for details.

from .sigfigs import sigfigs
#import craterstats.gm as gm

def convert_unit(v,unit,sf=None):
    """
    return string(s) with appropriate magnitude units
    """

    units = (
        zip(['Ga','Ma','ka','a'],[1.,1e-3,1e-6,1e-9]),
        zip(['m','km','cm','mm','inch'],[1e0,1e3,1e-2,1e-3,0.0254]),
        zip(['GB','MB','kB','bytes'],[1e9,1e6,1e3,1.]),
    )

    out_units = (
        (['Ga', 'Ma', 'ka', 'a'], [1., 1e-3, 1e-6, 1e-9]),
        (['km', 'm', 'cm', 'mm'], [1e3, 1., 1e-2, 1e-3]),
        (['GB', 'MB', 'kB', 'bytes'], [1e9, 1e6, 1e3, 1.]),
    )

    a = next(
        ((i, j, factor)
         for i, group in enumerate(units)
         for j, (name, factor) in enumerate(group)
         if name.strip() == unit),
        None
    )

    if a is None:
        return f'{v:{f}} {unit}'

    i, j, factor = a
    base_value = v * factor
    names, factors = out_units[i]
    result, name = base_value / factors[-1], names[-1]

    for name_out, factor_out in zip(names, factors):
        x = base_value / factor_out
        if abs(x) >= 1:
            result, name = x, name_out
            break

    out = f"{result:0.5g}" if sf is None else sigfigs(result, sf)

    return f'{out} {name}'


if __name__ == '__main__':
    print(convert_unit(.06,"km"))
    print(convert_unit(6, "km"))
    print(convert_unit(6010, "m"))
    print(convert_unit(6010, "bytes"))
    print(convert_unit(12, "inch"))
    print(convert_unit(6000, "km"))
    print(convert_unit(6000, "km", sf=2))
    print(convert_unit(.06012, "km",sf=2))