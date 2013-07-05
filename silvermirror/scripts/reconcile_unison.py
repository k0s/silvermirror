#!/usr/bin/env python

'''
reconcile unison with remote sources
'''

import optparse
import os
import sys

here = os.path.dirname(os.path.realpath(__file__))

def main(args=sys.argv[1:]):

        usage = '%prog [options]'
            parser = optparse.OptionParser(usage=usage, description=__doc__)
                options, args = options.parse_args(args)

                if __name__ == '__main__':
                        main()
