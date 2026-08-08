import { Component } from '@angular/core';
import { MatTabsModule } from '@angular/material/tabs';
import { Accounts } from '../accounts/accounts';
import { Categories } from '../categories/categories';

@Component({
  selector: 'app-parameters',
  imports: [Accounts, Categories, MatTabsModule],
  templateUrl: './parameters.html',
  styleUrl: './parameters.css',
})
export class Parameters {}
