import astropy.io.fits
import numpy as np
import argparse
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

import matplotlib
matplotlib.rc('text', usetex=True)

def read_qe(qefile, hdunum, args):
    with astropy.io.fits.open(qefile) as hdulist:
        data = hdulist[hdunum].data
        energy = data['energy']
        try:
            qe = data['qe']
        # Vinay's format is a bit different
        except:
            qe = data['newqe']
            energy = energy[0]
            qe = qe[0]

    return energy, qe

def main():
    parser = argparse.ArgumentParser(
        description='Compare HRC-I QE files, plotting new/old.'
    )
    parser.add_argument('-y', '--ylabel', help='Y axis label', default=r'\textrm{New / Old')
    parser.add_argument('-t', '--title', help='Plot title', default=r'\textrm{HRC-I QE Ratio}')
    parser.add_argument('-o', '--outfile', help='Output file name')
    parser.add_argument('-w', '--wav', action='store_true', help="Plot wavelength.")
    parser.add_argument('old')
    parser.add_argument('new')
    args = parser.parse_args()

    e1, qe1 = read_qe(args.old, 1, args)
    e2, qe2 = read_qe(args.new, 1, args)

    ratio = qe2 / np.interp(e2, e1, qe1)
    y = ratio
    ylabel = 'Ratio'

    x = e2
    xlabel = 'Energy'

    if args.wav:
        x = 12.39854 / e2
        xlabel = r'\textrm{Wavelength (\AA)}'

    plt.plot(x, y)
    plt.xlabel(xlabel)
    plt.ylabel(args.ylabel)
    plt.title(args.title)

    plt.tight_layout()

    if (args.outfile): plt.savefig(args.outfile)
    else: plt.show()

    plt.close()



if __name__ == '__main__':
    main()
