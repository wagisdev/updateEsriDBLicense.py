#-------------------------------------------------------------------------------
# Name:        Update Database Licenses
# Purpose:  
#
# Author:      John Spence
#
#
#
# Created:      16 March 2022
# Modified:
# Modification Purpose:
#
#
#-------------------------------------------------------------------------------


# 888888888888888888888888888888888888888888888888888888888888888888888888888888
# ------------------------------- Configuration --------------------------------
#   Adjust the settings below to match your org. eMail functionality is not 
#   present currently, though obviously can be built in later.
#
# ------------------------------- Dependencies ---------------------------------
#
#
#
# 888888888888888888888888888888888888888888888888888888888888888888888888888888

# Databases to Update
dbWorkload = [(r'GISDevDB\GISDEV', ['Carta', 'DDMP', 'FEMAFloodplain2020', 'LIS', 'PARKSAM2022KW', 'WebGISDEV']), 
              (r'GISTESTDB\GIS', ['AMI', 'Archive', 'Carta', 'CartaEdit', 'GISScratch', 'LIS', 'OSPFiber', 'PrintGIS', 'Rasta', 'Survey', 'Utilities', 'WebGIS']),
              (r'GISWEBPRODDB\GISWEB', ['Carta', 'CartaEdit', 'GISScratch', 'WebGIS']),
              (r'GISPRODDB\GIS', ['Archive', 'Carta', 'GISDBA', 'LIS', 'OSPFiber', 'PrintGIS', 'Rasta', 'Survey', 'Utilities']),
              (r'', ['OSP']),
              (r'', ['PDGIS'])]

# New SDE License Location
sdeLicense = r'G:\Infrastructure\10.9.1 SDE License\keycodes'

# Temp Connection File Location
tempSDEConnLoc = r'D:\Temp'

# Send confirmation of rebuild to
adminNotify = ''

# Configure the e-mail server and other info here.
mail_server = ''
mail_from = ''

# ------------------------------------------------------------------------------
# DO NOT UPDATE BELOW THIS LINE OR RISK DOOM AND DISPAIR!  Have a nice day!
# ------------------------------------------------------------------------------

import arcpy
import datetime
import time
import os
import csv

#-------------------------------------------------------------------------------
#
#
#                                 Functions
#
#
#-------------------------------------------------------------------------------

def main():
#-------------------------------------------------------------------------------
# Name:        Function - main
# Purpose:  Starts the whole thing.
#-------------------------------------------------------------------------------

    obtainWorkspace()



    return

def createConnection(targetDBName, tempdbInstance):
#-------------------------------------------------------------------------------
# Name:        Function - main
# Purpose:  Starts the whole thing.
#-------------------------------------------------------------------------------

    targetPath = tempSDEConnLoc + r'\target.sde'
    cleanWorkspace(targetPath)

    arcpy.CreateDatabaseConnection_management(tempSDEConnLoc,
                                            'target.sde',
                                            'SQL_SERVER',
                                            tempdbInstance,
                                            'OPERATING_SYSTEM_AUTH',
                                            '#',
                                            '#',
                                            '#',
                                            targetDBName)

    return (targetPath)

def obtainWorkspace():
#-------------------------------------------------------------------------------
# Name:        Function - main
# Purpose:  Starts the whole thing.
#-------------------------------------------------------------------------------

    for loc in dbWorkload:
        tempdbInstance = loc[0]
        dblist = loc[1]
        for db in dblist:
            targetDBName = db
            print ('Processing {} on {}'.format(targetDBName, tempdbInstance))
            print ('    Creating SDE Connection...')
            targetPath = createConnection(targetDBName, tempdbInstance)
            print ('    Updating license...')
            updateLicense(targetPath)
            print ('    Cleaning up workspace...')
            cleanWorkspace(targetPath)

    return


def cleanWorkspace(targetPath):
#-------------------------------------------------------------------------------
# Name:        Function - main
# Purpose:  Starts the whole thing.
#-------------------------------------------------------------------------------

    if os.path.exists(targetPath):
        os.remove(targetPath)
        print ('    File Purged.')

    return

def updateLicense(targetPath):
#-------------------------------------------------------------------------------
# Name:        Function - main
# Purpose:  Starts the whole thing.
#-------------------------------------------------------------------------------

    arcpy.management.UpdateEnterpriseGeodatabaseLicense(targetPath, sdeLicense)

    return

#-------------------------------------------------------------------------------
#
#
#                                 MAIN SCRIPT
#
#
#-------------------------------------------------------------------------------

if __name__ == "__main__":
    main()
